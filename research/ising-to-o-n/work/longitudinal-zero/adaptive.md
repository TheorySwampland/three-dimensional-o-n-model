# 保持一个自旋读数的后验线方向与开路损失

取有限无场铁磁圆周图，边强 $J_{ij}\ge0$，令 $s_i\in S^1$。记
$$
  K_{ij}=\tfrac12\mathbb E(s_i\cdot s_j),\qquad
  F=\sum_i d_i\cdot s_i,\qquad H_i=|d_i|,
        \qquad e_i=d_i/H_i .
$$
$d_i$ 为任意确定实平面向量，零值处 $e_i$ 任取单位向量。$F$ 的方差与把所有 $d_i$ 对齐时的差为
$$
              \Delta=\sum_{ij}H_i H_j K_{ij}(1-e_i\cdot e_j)\ge0 .
$$
以下构造一组逐点的随机实直线方向 $u_i$。观测时保持 $F$ 的后验均值为零，最后的条件自旋各只剩两个可能值。一般的自旋协方差上界在每次走过边 $ij$ 时可以多取 $|u_i\cdot u_j|$，实际路上的总损失由 $\Delta$ 控制。

## 路上的结论

使用[标记路的半径参数](../continuity/noisy-path.md#一条带削弱参数的路)在 $N=2$ 下的记号。由 $i$ 到 $j$ 的开路连同沿途参数记为 $\gamma$，其归一概率为 $\mathbb P_{ij}$，未归一质量为 $K_{ij}$。终止后的半径记为 $p_x\in[0,1]$。给定 $\gamma$，另抽一张在作用中以 $p_xs_x$ 代替 $s_x$ 的真实圆周图，再把 $p_xs_x$ 送入下节的观测规则。期望 $\mathbb E_{ij,*}$ 同时包含路、这张图及全部观测噪声。

观测有精度参数 $T\to\infty$。在每点得到正半定二阶精度矩阵 $B_x$，迹为 $T$，最小特征值 $\lambda_x$，对应单位向量 $u_x$。特别地，在正交于 $u_x$ 的方向精度至少为 $T/2$。用 $E(\gamma)$ 表示逐步走过的边表，重访重复相乘。对任意 $d$ 有
$$
 \boxed{\begin{aligned}
  \limsup_{T\to\infty}
   \sum_{ij} H_i H_j K_{ij}\,\mathbb E_{ij,*}
     \left[1-
        e^{-\frac12\sum_x\lambda_x(1-p_x^2)}
        |e_i\cdot u_i|\,|e_j\cdot u_j|
        \prod_{ab\in E(\gamma)}|u_a\cdot u_b|\right]\le\Delta .
 \end{aligned}}                                                        \tag{1}
$$
若 $K_{ij}=0$，相应项取零。方向和最小特征值由观测记录按同一个规则读出，观测规则只用原图参数和 $d$。在 $\mathbb E_{ij,*}$ 内输入确实是被该路削弱的自旋，不能换为未削弱样本。

例如 $L,R$ 为不交支撑的非负权，$e_Y,e_Z$ 正交，取
$$
                 d_i=L_i e_Y+R_i e_Z .
$$
则 $\Delta=2L^{\mathsf T} K R$。将
$$
    W(\gamma)=\sum_x\lambda_x(1-p_x^2)
       +1-(e_i\cdot u_i)^2+1-(e_j\cdot u_j)^2
       +\sum_{ab\in E(\gamma)}[1-(u_a\cdot u_b)^2]
$$
代入 (1)，由 $a\le e^{-(1-a^2)/2}$ 对 $0\le a\le1$ 成立，得到
$$
     \limsup_{T\to\infty}
     \sum_{ij}H_iH_j K_{ij}\,\mathbb E_{ij,*}\min(1,W(\gamma))
                        \le C L^{\mathsf T} K R .                      \tag{2}
$$
大角度损失在此被截到一。末节说明小角度极限时的适用范围。

## 自适应观测

先在原单位自旋上定义规则。固定正整数 $T$，依次在各点各做 $T^3$ 次精度 $\epsilon=T^{-2}$ 的观测。可使用任一预先指定的点序。在 $x$ 做下一步时，给定此前全部记录，取实单位向量 $v$ 与
$$
                         \operatorname{Cov}(s_x,F\mid\text{此前记录})
$$
垂直。若此向量为零也按固定可测规则选择。记录
$$
                   z=\sqrt\epsilon\,v\cdot s_x+\xi ,
$$
$\xi$ 每步为新标准高斯。把该点各次的 $\epsilon vv^{\mathsf T}$ 及 $\sqrt\epsilon z v$ 分别累加成 $B_x,a_x$。记最后的记录为 $\mathcal H$。以每个 $z$ 为标准高斯的乘积作为参考，给定任意真实输入向量表 $b$ 的似然为
$$
          {\cal L}(\mathcal H;b)=
          \exp\sum_x\left(a_x\cdot b_x-\tfrac12 b_x^\top B_x b_x\right).
                                                                         \tag{3}
$$
因为方向只用过去，似然对每份 $b$ 都积分为一。规则始终按原图更新，此性质在输入改为 $p_x s_x$ 后仍成立。

有
$$
                          \mathbb E\big[\mathbb E(F\mid\mathcal H)^2\big]
                                               =O(T^{-1}) .
$$
确实每一步的后验均值增量条件二阶矩至多为 $C\|F\|_\infty^2\epsilon^2$，因一阶项为所选协方差在 $v$ 的投影，恰好为零。余项由 $|v\cdot s_x|\le1$ 对似然展开即可，例如二阶项绝对值不超过
$C\epsilon(1+z^2)e^{C\sqrt\epsilon |z|+C\epsilon}$，分母倒数至多 $e^{\sqrt\epsilon|z|+\epsilon/2}$。再用鞅差正交及有限点数。此处及下一节对每个固定有限图取极限。

## 最后精确给出一个坐标

令 $n_i$ 为与 $u_i$ 垂直的单位向量。特征值相等时也以固定可测规则取这组基。补充记录
$$
                  c_i=n_i\cdot s_i,\quad
             s_i=c_i n_i+r_i\sigma_i u_i,\qquad
             r_i=\sqrt{1-c_i^2},\quad \sigma_i\in\{-1,1\} .
$$
补充后的 $F$ 条件均值依然在二阶均方中趋于零。下面处理这种最终精确观测的代价，特别不要求沿 $u_i$ 的场有固定上界。

给定真实自旋，$W_i=a_i-B_i s_i$ 是各次 $\sqrt\epsilon v\xi$ 增量的和。对任一固定向量 $b$，条件期望
$\mathbb E[\exp(b\cdot W_i-b^\top B_i b/2)\mid s]=1$。以标准二维高斯对 $b$ 积分并用 Jensen 得
$$
          \mathbb E\big[ W_i^\top(I+B_i)^{-1}W_i\big]\le2\log(1+T).
$$
所以记录可测的 $n_i\cdot a_i/(T-\lambda_i)$ 截到 $[-1,1]$ 后，对 $c_i$ 的均方误差是 $O(\log(1+T)/T)$。

在 $\mathcal H,c$ 给定后，$\lambda_i r_i^2$ 的项与符号无关。故条件均值 $g(c)=\mathbb E[F\mid\mathcal H,c]$ 可这样计算。先独立取
$$
      \Pr(\sigma_i=\sigma)=
              \frac{e^{\sigma r_i a_i\cdot u_i}}
                   {2\cosh(r_i a_i\cdot u_i)}.
$$
再按原图的边作用重权。作为 $c$ 的函数，$g$ 对所有记录有共同的 $1/2$ 阶 Hölder 界。事实上对任意实 $a$，$r\sigma$ 的这类二点分布在 $r,r'$ 间的平均绝对搬运距离至多为 $C|r-r'|$。用同一个均匀数耦合两符号，多支付的部分至多
$\min(r,r')|\tanh(ar)-\tanh(ar')|$，由 $\sup_{x\ge0}x/\cosh^2 x<\infty$ 即得。原边权及边权乘 $F$ 对自旋均为有界 Lipschitz 函数，分母有固定正下界，$|r_i-r_i'|\le\sqrt{2|c_i-c_i'|}$，故所需的一致界成立。将 $c$ 换成上述估计量，条件方差趋零。合用前节得到
$$
                    \lim_{T\to\infty}
                      \mathbb E\big[\mathbb E(F\mid\mathcal H,c)^2\big]=0 .
                                                                         \tag{4}
$$

## 线模型的配对核

给定 $\mathcal H,c$ 后，符号是实 Ising 图，边为
$J_{xy}r_x r_y(u_x\cdot u_y)$，场含 $r_x a_x\cdot u_x$ 和各条边的线性项。对这个条件图应用[实向量场的协方差支配](../continuity/real-wick.md#被标记的一条路)在 $N=1$ 的情形。标记边按 $J_{xy}r_xr_y|u_x\cdot u_y|$ 计，终点标记按 $r_i H_i|e_i\cdot u_i|$ 计。得到条件方差的上界。

说明把这条上界中的开路逐项传回圆周图时的测度。对 $N$ 维原标记路，某点访问了 $k\ge1$ 次时，将各次半径缩放合成最终半径 $p$，在剩余未归一配分之外的该点测度恰为
$$
            \frac{p^{N-1}(1-p^2)^{k-1}}{2^{k-1}(k-1)!}\,dp .          \tag{5}
$$
终止也算一次。事实上[逐次展开](../continuity/noisy-path.md#一条带削弱参数的路)中这一点第 $j$ 次因子 $u$ 的总幂为 $N-1+2(k-j)$，每个后来被指定的配对贡献两条腿。其中待配的终点腿若后来才接入，也计入两条腿。于是变量 $u^2$ 的乘积密度由逐次积分得到 (5)，或用各阶矩相等验证。没有访问的点留在半径一。

在圆周的 (5) 上乘均匀角概率，改为平面直角坐标 $(c,x)$，分别是沿 $n_i,u_i$ 的坐标，$p^2=c^2+x^2$。再置 $x=r_i z\sigma$，$0\le z\le1$。恰得到
$$
       \frac{dc}{\pi\sqrt{1-c^2}}\ \frac12\sum_{\sigma=\pm1}
              r_i^{2k}
               \frac{(1-z^2)^{k-1}}{2^{k-1}(k-1)!}\,dz .              \tag{6}
$$
其中第一项为普通单位圆的投影先验，末尾正是 $N=1$ 的开路测度。$r_i^{2k}$ 提供了标记边及终点所需的全部半径因子。没有访问的点直接用通常的投影先验与公平符号。

还要核对真实二次倾斜。给定记录和 $c$ 时，符号配分内原本没有二次项，因为沿 $u_i$ 的项为常数 $-\lambda_i r_i^2/2$。故在对符号开路削弱半径时，仍要保留这个常数。与把 $b_i=c n_i+r_i z\sigma u_i$ 直接放在 (3) 中相比，恰好多因子
$$
                   e^{-\lambda_i r_i^2(1-z^2)/2}
                         =e^{-\lambda_i(1-p^2)/2}.
$$
除此之外，原边作用和线性场在剩余图中全部按该 $b_i$ 取值。用 (6) 逐点替换，再按真实记录平均以消去条件分母，便得到
$$
 \mathbb E\operatorname{Var}(F\mid\mathcal H,c)
  \le\sum_{ij}H_i H_j K_{ij}\,\mathbb E_{ij,*}
       \left[e^{-\frac12\sum_x\lambda_x(1-p_x^2)}
                |e_i\cdot u_i|\, |e_j\cdot u_j|
                   \prod_{ab\in E(\gamma)}|u_a\cdot u_b|\right].
                                                                         \tag{7}
$$
这里对每份记录先定 $u_i,n_i$ 再作坐标变换，因此即使它们依赖记录也没有额外的 Jacobian。最终依 (3) 的似然把记录解释为削弱自旋产生的观测。由 (4) 及全方差即得 (1)。

## 两个后果和限制

第一，把右端方向改为 $\cos\delta\,e_Y+\sin\delta\,e_Z$，有 $\Delta=2(1-\cos\delta)L^\top K R$。此时方向、精度及观测规则也相应改变。对任意固定 $M<\infty$，若 $M\delta^2\le1$，则
$$
   \limsup_{T\to\infty}\sum_{ij}H_iH_jK_{ij}
        \mathbb E_{ij,*}\min\{M,W(\gamma)/\delta^2\}
                            \le C L^\top K R .
$$
这里只先对每个非零角做自适应观测，再看这个截断界，不从中断言各方向可逐样本微分。

第二，在任意有限 $O(N)$ 铁磁图上，若所有原场都正交于 $Y,Z$ 平面，先给定该平面外的自旋坐标。给定每点的平面半径 $q_i$ 后就是这里的圆周模型，边强为 $J_{ij}q_iq_j$，向量 $d_i$ 换为 $q_i d_i$。对每份外部记录用 (1)，再平均即可。此时以原模型的 $K_{ij}=\mathbb E Y_iY_j$ 计算右端，左端的每份路径从相应圆周模型抽出。特别在[齐次场样本](../ising-ii/prism/uniform.md)中可把上界取为 $2\gamma$。

式 (1) 的上界适用于对齐源产生的全部开路质量，同时含两端之间的路与两类同侧返回路。若只看跨端路并允许它们全部损失，上界已经足以支付。因此还需要把保留下来的同侧路信息与物理的跨端净流联系起来，不能由 (2) 单独推出跨端路的长度下界。
