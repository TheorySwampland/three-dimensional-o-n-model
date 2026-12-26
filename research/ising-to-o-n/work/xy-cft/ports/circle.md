# 圆周报告留下的全部真相位

**有限图推导，待复核。** 在相隔缓冲区的片中，每片先任选一个随整体旋转同转的圆周变量。给它加角噪声，随后在后验上用整层**真相位**的局部函数。对任意频率、任意可测函数、重叠支撑一起得到两端配对界。只使用缓冲区的对齐曲率和角噪声，免去片中格点数以及磁极限假设。若事先已给各片的完整相对角表，同一后验界就控制局部的全部真角函数。

## 原格和实验

在有限零场铁磁 XY 图选互不相交、彼此无边的区域 $B_i$，内取 $A_i\subset B_i$，$i$ 在有限集 $I$ 中。要求
$$
                   T(A_i,B_i^c)\le K ,
$$
即两端全对齐相对扭转的曲率有界。在三维取半径 $r$ 的内盒、半径 $4r$ 的外盒时，[标准柱曲率 H](../../os/vector/twist.md)足够。每个 $A_i$ 读一枚相位 $\phi_i$，整体转角 $s$ 时增加 $s$。允许先看相对角型再选相位。用 $W$ 记 $B_i$ 并集外所有真角和每个 $A_i$ 的相对角型。终端 $T$ 和初始表 $D$ 从 $W$ 联合产生，可以包括独立私有随机数。在此把用来选相位的随机数也并入 $W$。

以下用 $H$ 另记圆周 Haar 概率，$Q_i$ 为任意角噪声律。固定 $1\le t\le2$ 时从各 $\phi_i$ 独立给出
$$
   Y_i=\phi_i+\eta_i,\qquad
   \mathcal L(\eta_i)=K_{i,t}=e^{-t}Q_i+(1-e^{-t})H .
$$
只公开 $Y_i$。再令 $t$ 在 $[1,2]$ 上均匀，和 $D,Y$ 一同给出，记作 $\mathcal F$。设有 $m$ 层，层号 $j$ 各带一张支撑表 $\mathcal A_j$，每个支撑 $A$ 是一些片的指标。每个 $i$ 至多出现于 $b$ 层，且每层有
$$
       \left|\bigcup_{A\in\mathcal A_j,\ i\in A} A\right|\le d ,
                      \qquad d\ge1 .
$$
在给定 $\mathcal F$ 以后的二阶空间中，令 $\Pi_{j,T}$ 为到常数和所有 $g_A(\phi_A)$ 的闭线性张成的正交投影，限制到中心化的 $T$ 函数上。记 $J=I(T:Y\mid D,t=1)$，即在固定时间一计算。

* 若 $Q_i=\delta_0$，即以一定概率给出真值，其余时间给独立均匀值，且不指明是否给了真值，则
$$
       \boxed{\qquad
          \frac1m\sum_j E\|\Pi_{j,T}\|_{\rm HS}^2
                    \le \frac{b}{m} e^{C_K d} J .
       \qquad}                                                     \tag{1}
$$
* 若 $|\widehat Q_i(n)|\ge e^{-\lambda |n|}$，$\lambda>0$，例如可取圆周 Poisson 核，则对任意整数 $L\ge0$，
$$
 \boxed{\quad
   \frac1m\sum_j E\|\Pi_{j,T}\|_{\rm HS}^2
    \le \frac{b}{m}e^{C_K d}
          \left[e^{2\lambda L}J
             + |I|\left(\frac{(C_K d)^{L+1}}{(L+1)!}\right)^2\right].
      \quad}                                                       \tag{2}
$$

两式皆允许自选后验二阶单位球中的两个端测，再分别投影做配对。$J$ 可用 $I(T:W\mid D)$ 或有限终端的熵代替。在[一整层的几何](band.md#共同输入)下，每层只保留一组相隔缓冲距离的片，$b$ 有界，$m\asymp N$，$|I|\lesssim N^3$。若 $J$ 有界，(1) 给固定邻域的 $O(N^{-1})$，(2) 对任意 $\epsilon>0$ 给 $O_\epsilon(N^{-1+\epsilon})$，两式也都允许 $d\le c_{\epsilon,K,\lambda}\log N$ 时的后一界。对 (2) 先取 $L=\lceil c\log N\rceil$，$c$ 充分小，再让 $d/\log N$ 更小即可。

## 一枚角的耗散

给定 $W$ 后，各 $\phi_i$ 独立，且其 Haar 密度 $w_i$ 一致满足
$$
        c_K\le w_i\le C_K,\qquad
              |\widehat w_i(n)|\le K^{|n|}/|n|! .                   \tag{3}
$$
这是[任意背景的整圈振幅与谐波 (5)、(7)](../locality/orbit.md)。已知角型只改变转角的起点。外角给定以后各块内部独立，再逐块给角型，独立性仍在。以下固定 $t$，$Y$ 的联合密度是各 $w_i*K_{i,t}$ 的乘积再混合，因此有限表可直接求导。先令终端只有有限字母。

在 $D,Y_{-i}$ 下，记 $\nu$ 为终端先验，$f_x(y), f(y)$ 为再给 $T=x$ 和不给时 $Y_i$ 的 Haar 密度。置
$$
       J_i(t)=E\int\|f_x-f\|_2^2\,d\nu(x) .
$$
让每个坐标有独立时间。由互信息链式法则，只微分第 $i$ 个时间时，$D,Y_{-i}$ 的律及 $\nu$ 保持不变。$f_x'=1-f_x$，$f'=1-f$，故
$$
   -\partial_{t_i} I(T:Y\mid D)
      = E\iint(f_x-1)\log(f_x/f)\,dH\,d\nu
      \ge c_K J_i(t).
$$
将原积分写成
$$
     E\int\left[\int f_x\log(f_x/f)\,d\nu
                  +\log f-\int\log f_x\,d\nu\right]dH .
$$
第二项与第三项的和非负，第一项由 (3) 和 $u\log u$ 的一致严格凸性给所需二次界。沿对角积分得
$$
                        \int_1^2\sum_i J_i(t)\,dt\le C_K J.        \tag{4}
$$

## 一小组真相位

给定 $D,Y_{-S}$，此处 $S\subset I$，$1\le s=|S|\le d$。改用 $\nu$ 记此时的终端先验。写 $g_x,g$ 为再给与不给 $T=x$ 的真相位 $\phi_S$ 密度，$h_x,h$ 为相应的 $Y_S$ 密度。都是对相应乘积 Haar 计算，均在 $[e^{-C_Ks},e^{C_Ks}]$ 内。于是
$$
        E\int\|h_x-h\|_2^2\,d\nu(x)
              \le e^{C_Ks}\sum_{i\in S}J_i(t) .                   \tag{5}
$$
为此对 $h_x/h$ 用乘积 Haar 的方差张量化。它的 $h$ 加权平均为一，故与一的平方距离至多 $e^{C_Ks}$ 倍的 Haar 方差。计算第 $i$ 项时在其余坐标 $y_{S-\{i\}}$ 不动下有 $h_x/h=(h_{x,-i}/h_{-i})(f_x/f)$，下标 $-i$ 表在 $S$ 上边缘化掉该坐标。用常数 $h_{x,-i}/h_{-i}$ 代替该坐标平均，再把其余坐标与终端的积分换成密度 $h_{x,-i}$，每步只损 $e^{C_Ks}$，即得 (5)。

卷积把每个 Fourier 项乘以对应的特征函数乘积。总次数 $|n|_1\le L$ 时该乘积模至少为 $e^{-2s-\lambda L}$。由 (3)，余下各次系数绝对值之和至多
$$
        2\sum_{k>L}(2Ks)^k/k!
                 \le e^{C_Ks}(C_Ks)^{L+1}/(L+1)! .
$$
所以 (5) 控制 $g_x-g$ 的平方积分，只须对右侧乘 $e^{C_Ks+2\lambda L}$ 再加这一尾和的平方。当 $Q_i=\delta_0$ 时可直接在所有频率上逆卷积，免去尾项。

给定实际 $y_S$，以 $\rho_{S,y}$ 表各 $y_i-\eta_i$ 的独立乘积律，这里的 $\eta_i$ 重新独立抽 $K_{i,t}$。真相位的两个后验密度相对于此参考为 $g_x/h_x(y_S)$ 与 $g/h(y_S)$。写
$$
     M_S= \int\left\|\frac{g_x}{h_x(y_S)}
                         -\frac{g}{h(y_S)}\right\|_{L^2(\rho_{S,y})}^2
                                     dP(T=x\mid \mathcal F).
$$
分开两项差，用一致上、下界，再以 $dH^S(y_S)d\nu(x)$ 和真实密度 $h_x(y_S)$ 积分。注意 $\int\rho_{S,y}\,dH^S(y_S)=H^S$，即使噪声有原子也成立。故
$$
       E[M_S\mid t]\le e^{C_Ks}
         \left[e^{2\lambda L}\sum_{i\in S}J_i(t)
                    +\left(\frac{(C_Ks)^{L+1}}{(L+1)!}\right)^2\right].
                                                                    \tag{6}
$$

## 一层联合投影

现在固定整份 $\mathcal F$。把一层任意有界局部函数和 $g$ 在参考积律 $\rho_{I,y}$ 中逐坐标作正交分解，记各项为 $g_S$，非空 $S$ 必为某个支撑的子集。令 $D_i$ 为该层所有含 $i$ 的支撑的并。若 $P_i$ 表参考下的第 $i$ 坐标平均，$(1-P_i)g$ 只用到 $D_i$。给定 $W,\mathcal F$ 后，真实各片相位仍独立，对参考的逐片密度在 $[c'_K,C'_K]$ 内。取 $P_i^W$ 为在这个积律中的第 $i$ 坐标平均，则
$$
 \begin{aligned}
     \sum_{S\ni i}\|g_S\|_{L^2(\rho_{S,y})}^2
          &\le \|(1-P_i^W)g\|_{L^2(\rho_{D_i,y})}^2\\
          &\le e^{C_Kd}E[|(1-P_i^W)g|^2\mid W,\mathcal F].
 \end{aligned}
$$
第一步因参考下 $P_i g$ 为最优近似。给定 $W,\mathcal F$ 的分解也只含阶数至多 $d$ 的项，所以右端先对 $i$ 求和再平均 $W$，至多为 $d e^{C_Kd}\operatorname{Var}(g\mid\mathcal F)$。

对任一中心化终端测试与 $g$ 的配对，在 $S$ 上作 Cauchy，使用上式及 $g_S$ 所见的后验密度差。对终端正交基用 Parseval 就得
$$
         \|\Pi_{j,T}\|_{\rm HS}^2
             \le e^{C_Kd}\sum_{S\ne\varnothing}M_S ,
$$
只对上述允许的 $S$ 求和。每个 $i$ 在每层至多属于 $2^d$ 项。结合 (4)、(6) 即得 (1)、(2)。一般终端可用递增有限分割逼近，局部函数按二阶闭包取极限。

这里 $D$ 可以完全不读角型，也可先给每个 $A_i$ 的完整相对角型。当角型已经给定时，每个支撑内的全部原角都是对应相位的函数。若取横跨缓冲区的原角或者要把预先给出的各片角型一起计入投影，则以上界尚未控制该额外部分。加角噪声也与只给逐点高斯白噪声的试验不同。
