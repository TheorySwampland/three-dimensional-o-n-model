# 正场二阶长度与同一个单轴磁窗

取三维最近邻零场单位球面铁磁，$3\le N<\infty$，固定 $\beta>0$，假设 $m_*=0$ 且零场偶周期极限的点积二点不可和，包括[两个临界端点](../../continuity/sphere.md)。记唯一平移不变态为 $\pi$，齐次场 $hX$ 的平移不变态为 $\pi_h$。取正交坐标 $X,Y$，沿用[正场记号](../../continuity/response-volume.md)
$$
 K_h(x)=\pi_h(Y_0Y_x),\quad M(h)=\pi_h(X_0),\quad
 \chi(h)=M(h)/h=\sum_x K_h(x),\quad
 \xi(h)^2=\frac1{6\chi(h)}\sum_x |x|^2 K_h(x).
$$
写 $\rho(h)=hM(h)\xi(h)^2$，$Q(h)=hM(h)\xi(h)^3$。以下为研究推导，待复核。

## 一　判据

选 $h_j$ 使 $R_j=\chi(h_j)=2^j$，从充分大的 $j_0$ 起。这样的 $h_j\to0$ 存在，因为 $\chi$ 在正轴连续且在零点发散。令
$$
   A_j=\sqrt{R_j}\rho(h_j),\qquad
   D_n=\sum_{j=j_0}^n A_j^{-2}.
$$
假设
$$
                    \boxed{\qquad D_n\to\infty .\qquad}                \tag{1}
$$
例如只需 $Q(h_j)=O(\sqrt j)$，或沿任一 $h\downarrow0$ 的子列 $Q(h)$ 有界。后一例允许将 $R_j$ 换成任意 $R_j\ge 2R_{j-1}$ 的磁化率序列。事实上[正场最大相关界](../../continuity/density-energy.md#四三次量级的下界出现频率)给 $\chi\le C\xi^2$，故 $A_j\le C Q(h_j)$。

在上述两个端点还可用零场单平面化学势增压检验。若 $g(u)=O(u^3\sqrt{\log(1/u)})$，则 $Q(h)=O(\sqrt{\log(1/h)})$。事实上令 $r=(hM(h))^{-1/3}$，在[联合压强比较 (6)](../../continuity/density-energy.md#二与齐次磁场的联合凸性)取 $u=r^{-1}(\log r)^{-1/6}$，得 $u^2\rho(h)\lesssim g(2u)+hM(h)\lesssim r^{-3}$，故 $Q(h)=(r\rho(h))^{3/2}\lesssim\sqrt{\log r}$。由同文 (8) 的 $\chi(h)\gtrsim h^{-1/2}$，在 $\chi(h_j)=2^j$ 上有 $\log r\lesssim j$，遂得 (1)。

在 (1) 下有以下结论。

* 对任何 Gibbs 态 $\eta$，令 $\bar\eta$ 为共同正交旋转平均，$r=(|X_i|)_i$。则
$$
            \|\eta-\pi\|_{\rm TV}=\|\bar\eta_r-\pi_r\|_{\rm TV}.
                                                                         \tag{2}
$$
  右侧对几乎每个固定轴也可以用原来的 $\eta$。这是[单轴重叠](../../center-kernel/curve.md)的另一种充分条件。对 $N\le5$，(2) 已有[不需要 (1) 的证明](../../center-kernel/fourth.md)。
* 有一列确定的、对所有态相同的单轴磁窗 $Z_n$，使得
$$
      \pi(|Z_n|>1)\to0,\qquad
      \lambda(|Z_n|>1)\to1                                             \tag{3}
$$
  对以下任一种 $\lambda\ne\pi$ 成立。第一种是纯 Gibbs 态且在其各基轴真实幅度表上各自具有唯一的条件 Ising 态。第二种是[零场有限铁磁图的局部极限](../../os/vector/fixed.md)，这一种取 $N\ge4$，无须纯性或符号假设。特别是第二种里的任一异态与 $\pi$ 必互奇，单轴实值记录也已互奇。应用于普通自由立方体的任一异聚点时，先取该聚点，再增大磁窗。
* 判别任意态的奇异质量时，在 (3) 外只需再读这同一轴的绝对值环境中 Ising 规格是否唯一。特别，要得全体 Gibbs 态唯一，仍要排除两类异常。尚未在实际临界点证明 (1)。

## 二　从实际二阶尾重新启动指数衰减

取 $R=\chi(h)\ge1$，$h$ 充分小，$a>0$ 只依赖于 $\beta,N$ 且充分小。则
$$
      \sum_y (1+|y|_\infty)^2 e^{a|y|_\infty/R}K_h(y)
                    \le C R \xi(h)^2 .                               \tag{4}
$$
注意右边用实际的二阶长度，未把它代成 $R$。

在充分大的偶周期格上用[守恒流 (1)、(3)](../../ising-ii/prism/flow.md)，两槽取原点指示和齐次场表，记 $K^{\rm per},M^{\rm per}$ 为周期上的横核和磁化。其证明在 $N=3$ 也成立。事实上在 $X$ 方向齐次场中另加 $Z$ 方向任意场，尚有一根空轴 $Y$，用[实向量场协方差界](../../continuity/real-wick.md#被标记的一条路)即得该文二阶支配，余下用三根轴的旋转与矩非负性。于是流在 $y$ 的散度为 $M^{\rm per}\mathbf1_{y=0}-h K^{\rm per}(y)$，每条边的流量绝对值至多为 $2\beta M^{\rm per}$ 乘两端的横核之和。

先对以原点为中心的固定立方盒求散度，再送周期极限。令 $T(k)=\sum_{|y|_\infty>k}K_h(y)$，则对 $k\ge1$，
$$
          h T(k)\le C_\beta M(h)[T(k-1)-T(k+1)] .
$$
故 $T(k+1)\le (1+c_\beta/R)^{-1}T(k-1)$。从 $\lfloor k/2\rfloor$ 处开始迭代，得到
$$
           T(k)\le C e^{-c k/R} T(\lfloor k/2\rfloor).
$$
对权 $(1+k)^2e^{ak/R}$ 分部求和，权的一步差乘 $e^{-c k/R}$ 至多 $C(1+k)$。而 $\sum_{k\ge0}(1+k)T(\lfloor k/2\rfloor)\le C R\xi^2$，零阶项亦可吸收，即得 (4)。另从零处迭代可得 $\xi\le C R$。因此 $A_j^2\le C h_j^4 R_j^7=C M(h_j)^7/h_j^3$，与[此前的单尺度条件](../../center-kernel/curve.md#一结论)可直接比较。

## 三　反平方权

令
$$
  w_R(y)=(1+|y|_\infty)^{-2}e^{-a|y|_\infty/R},\qquad
  W_R=\sum_y w_R(y) X_y,\qquad U_j=R_j^{-1/2} W_{R_j}.
$$
对第一节中的任一异态 $\lambda$，存在固定非空有限集 $F$ 和常数 $c_\lambda>0$，使对每个充分小的 $h>0$ 都有
$$
    \boxed{\qquad
         \lambda\left[\left(\sum_{x\in F} X_x\right) W_{\chi(h)}\right]
                                      \ge c_\lambda/\rho(h).
         \qquad}                                                     \tag{5}
$$
这里还不需要 (1)。

对第一类用[纯态两端比较 (4)–(5)](../../center-kernel/pure.md#四同轴场的远端比较)，对第二类用[可逼近态的交叉行和 (11)](../../embedding/association/damping.md#任意零场可逼近态的交叉行和)。写 $K_\lambda(x,y)=\lambda(Y_xY_y)$。两种态均内部正交不变，且 $K_\lambda\ge0$，第一种用[条件符号与配对完成](../../center-kernel/completion.md)。因此都得到
$$
         c\le h\sum_y
          \sqrt{\left(\sum_{x\in F} K_\lambda(x,y)\right)
                        \left(\sum_{z\in F} K_h(y-z)\right)} .          \tag{6}
$$
具体地，异态有某个固定窗非负点积及同向非负场试验，在某点纵向均值不同。否则沿场积分得到各试验下同一轴的矩母函数，再用大场钉扎识别点积矩母函数，见[纵向恢复](../../embedding/association/center.md#从纵向试验恢复局部律)。因 $\pi_h\to\pi$，差对充分小的 $h$ 仍离零。在第一类中按所引纯态比较先给大盒加 $h$，固定 $h$ 下的加权行和允许传入极限，再用[单伙伴比较](../../embedding/association/center.md#局部试验和场的积分)把受试验的两份横核分别放大到未受试验的有限行之和。此步的符号展开与所用轴数无关，三分量也适用。第二类的 (11) 已是此形式。

将 (6) 的两个因子分别乘 $w_R(y)$ 和 $1/w_R(y)$，用 Cauchy 及 (4)，得
$$
          c^2\le C_F h^2 R\xi(h)^2
                          \sum_{x\in F,y} w_R(y)K_\lambda(x,y).
$$
固定平移只使 (4) 的权变一常数倍。由 $h^2R\xi^2=\rho(h)$ 和整体旋转，得到 (5)。

## 四　多尺度合并

由[临界零场二点上界](../../continuity/endpoint.md#定理)，对 $1\le R\le S$，
$$
      0\le\pi(W_R W_S)\le C R(1+\log(S/R)).
$$
事实上按 $1+|x|_\infty$ 的二进尺度 $u,v$ 分别拆两层。每对之和至多 $C\min(u,v)e^{-c(u/R+v/S)}$，因对较大的壳求 $1/(1+|x-y|)$ 的和至多是该半径的平方乘常数。先对 $v$ 后对 $u$ 求和即得。故 $\pi(U_j U_k)$ 逐行绝对和一致有界，这对一般 $R_{j+1}\ge2R_j$ 也成立。

取
$$
                    Z_n=D_n^{-3/4}\sum_{j=j_0}^n A_j^{-1} U_j .
$$
则 $\pi(Z_n^2)\le C D_n^{-1/2}$。而由 (5) 及各项非负，在任一所述异态中，
$$
     \|Z_n\|_{2,\lambda}\ge
       |F|^{-1}\lambda\left[\left(\sum_{x\in F}X_x\right)Z_n\right]
                          \ge c'_\lambda D_n^{1/4}
$$
对所有充分大的 $n$ 成立。各磁窗为非负绝对可和权，[小值幂上界 (2)](interval.md#二小值概率)给 (3)。取 $n_l$ 为 $D_n\ge 2^l$ 的首个指标，故对每个上述异态，沿该列最终 $|Z_{n_l}|>1$ 的事件概率一，在 $\pi$ 下概率零。这里用的是同一列，例外概率可和，常数可依赖于态。

## 五　任意 Gibbs 态的一根轴

固定轴，设 $U$ 是 $\beta r_i r_j$ 的 Ising 规格唯一的事件，由正负边界磁化极限可测地判断。定义只读 $r$、值在 $[0,1]$ 的函数 $B$。在 $U^c$ 置一，在 $U$ 上以唯一符号核补齐 $X$，取上一节最终超阈事件的条件概率。参考态 $\pi$ 下 $U$ 几乎必然成立，见[平稳符号替换](../../ising-ii/quartet.md#一维块也可只取绝对值)，故 $\pi(B)=0$。

对任一纯态 $\zeta\ne\pi$，$U$ 由尾决定，因为有限个幅度改变产生的有限边重权保持唯一性。若有正球面测度的一批轴使 $\zeta(U)=1$，则 $\zeta$ 在这些轴各自的镜像下不变，由给定正交补后的符号唯一性即知。镜像后的柱单项式期望关于轴是多项式，故 $\zeta$ 在整个 $O(N)$ 下不变。于是每根轴都有该符号唯一性，$\zeta$ 属于第一类。此时 (3) 的几乎处处版本给出 $\zeta(B)=1$，因为给定 $r$ 的实际符号正是所用唯一核。否则几乎每根轴有 $\zeta(U)=0$，同样 $\zeta(B)=1$。

将 $\eta$ 作尾纯分解，按轴和纯分量用 Fubini，得几乎每根轴 $\eta(B)$ 恰为去掉 $\pi$ 分量的质量，即 $\|\eta-\pi\|_{\rm TV}$，见[旋转平均与纯态分解](../../ising-ii/overlap.md#绝对连续部分的对称性)。对轴平均得到 $\bar\eta(B)$ 也等于此值。由数据处理得 (2)。
