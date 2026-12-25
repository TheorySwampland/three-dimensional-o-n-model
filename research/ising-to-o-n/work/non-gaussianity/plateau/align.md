# 大场留下的逐点半径在撤场后选出一个全局方向

**研究推导，待复核。** [改变纵场](turn.md)要求新的纵场与旧纵场两侧可比。下面撤去整个外场，并允许原先的场在不同位置取不同方向。给出的半径在格点尺度仍是随机的，只能从 Wick 平方得到磁场主项的长度。证明方向恒定用到横向符号正性给出的三角不等式。

## 场与重抽

沿用[大纵场的设定](stiff.md#设定)，三维最近邻球面、固定有限整数 $N\ge3$、$\beta_*$、W 和可积纪录的纯牛顿平台。隐藏 $k$ 根实轴，$2\le k\le N-1$，写成 $X_1,\ldots,X_k$，其余轴记为 $Z$。使用
$$
 X_{a,R}(v)=\frac{\sqrt2}{R^3\sqrt{g_R}}\sum_i s_i^a v(i/R),\qquad
 X_R(p)=\sum_{a=1}^k X_{a,R}(p_a) .
$$
取任意 $p=(p_1,\ldots,p_k)\in C_c^\infty(\mathbb R^3;\mathbb R^k)$，容许带号，记
$$
  F_a=G p_a,\quad G(x)=|x|^{-1},\quad P=|F|,\qquad
        A=\frac1{4\pi}\int |\nabla F|^2=\sum_a\int p_a F_a .
$$
以下设 $P$ 处处正，例如可有一根非负非零的分量，其余分量任意。

有限周期图先按 $\exp(t X_R(p))$ 倾斜并归一，再给出全部真实 $Z$，这确定隐藏轴在各点合起来的平方半径。保持这份资料，把隐藏轴用**无场**条件律 $\pi_0$ 重抽一次。若只给这份半径，隐藏轴的条件律也完全相同。记重抽后的磁窗为 $\widetilde X_R$。先取热力学及格距极限，再送 $t\to\infty$。则
$$
   \boxed{\qquad
       \widetilde X_{a,R}(v)/t\ \Longrightarrow\
                      \xi_a\int P v\quad(1\le a\le k),
       \qquad \xi\ \text{在 }S^{k-1}\text{ 上均匀}.
     \qquad}                                                        \tag{1}
$$
结论对任意有限组实光滑紧支磁窗联合成立，所有固定阶矩收敛。给定资料的条件矩也在每个固定有限次平均范数中趋于相应的确定值。特别是任意多个条件独立重抽在极限给出相互独立的全局方向。

## 全图能量上界

写 $\mu$ 为无场原律，
$$
           D=\frac{\exp(t X_R(p))}{\mathbb E_\mu\exp(t X_R(p))},
                       \qquad r=\mathbb E_\mu[D\mid Z] .
$$
重抽后全图相对 $\mu$ 的密度就是 $r$。对任意 $\delta>0$ 有
$$
          \limsup_R \mathbb E_\mu r^{1+\delta}
                    \le \exp\!\left(\delta(1+\delta)t^2 A/2\right).
                                                                    \tag{2}
$$
这只用 Jensen 及[固定实磁倾斜的矩收敛](stiff.md#设定)。

可先在每个固定 $t$ 取格距子极限。具体地，用一套可数稠密磁窗并同时取后面所需的 Wick 平方逼近。无场原律下磁场成为 $k$ 份独立中心牛顿场 $\Phi$，重抽后场律 $\nu_t$ 相对它仍有 (2) 的密度矩上界。确实可将密度 $r$ 一同取弱极限，由更高矩保证一致可积性，再投影到磁场即可。写
$$
      \|v\|_G^2=\sum_a\int v_a(Gv_a),\qquad
      \mathcal E(H)=(4\pi)^{-1}\int|\nabla H|^2 .
$$
由 (2) 及 Hölder，
$$
     \nu_t\left(|\Phi(v)|>t b\|v\|_G\right)
       \le 2\exp\!\left\{\frac{\delta t^2}2
                        \left(A-\frac{b^2}{1+\delta}\right)\right\}.
                                                                    \tag{3}
$$
这里 $v$ 取实向量窗。先取 $\delta=1$，得 $\Phi(v)/t$ 的任意固定实指数矩和绝对矩的一致界。再对每个 $b>\sqrt A$ 取充分小的 $\delta$，可知在任何共同弱极限中几乎必有
$$
                  |H(v)|\le \sqrt A\,\|v\|_G .
$$
先对可数有理向量空间同时取此结论，再作完备化，由能量对偶得到 $H\in\dot H^1(\mathbb R^3;\mathbb R^k)$ 及 $\mathcal E(H)\le A$。以后添入任何固定可数套光滑紧支窗也可同取。

## 长度约束

记 $Q(w)=\sum_{a=1}^k{:}\Phi_a^2{:}(w)$。固定 $t$ 时，重抽前后 $Q(w)$ 在任一共同格距极限中相同。确实由[块的总平方恢复](../thickness/square.md#总平方半径为一时)，在无场律下 $Q(w)$ 有只用所给半径的逼近，先以有限磁窗作点分裂，格距极限后去平滑。对重抽前后的两份边缘律，凭 $D,r$ 在固定 $t$ 的二阶矩上界可传递同一逼近误差，且两份半径相同。重抽前磁场为 $\Phi+tF$，所以
$$
                     Q(w)/t^2\longrightarrow \int wP^2
                          \qquad\text{在 }\nu_t\text{ 下依概率}.
                                                                    \tag{4}
$$

还要把左侧传给 $H$。在磁窗 Hilbert 空间中取一套由光滑紧支窗组成的实正交基 $v_j$。令 $Q_L(w)$ 为 $Q(w)$ 在前 $L$ 个高斯坐标上的条件均值。由于 $G^2$ 局部可积，$Q(w)$ 为平方可积的纯二阶混沌，
$$
                  \epsilon_L=\|Q(w)-Q_L(w)\|_{L^2(\Phi)}\to0 .
$$
在无场高斯律下有
$$
             \Pr\{|Q(w)-Q_L(w)|>s\}
                         \le C\exp(-c s/\epsilon_L).
$$
可将二阶混沌对角化为 $\sum_j\lambda_j(Z_j^2-1)$，$Z_j$ 为独立标准正态，$2\sum_j\lambda_j^2=\epsilon_L^2$，再在 $\pm c/\epsilon_L$ 用实指数矩即可。
在 (2) 中取 $\delta=1$ 并用 Cauchy，对任意 $\eta>0$，先取 $L$ 充分大即可令 $\nu_t(|Q(w)-Q_L(w)|>\eta t^2)$ 随 $t\to\infty$ 趋零。

固定 $L$ 时，
$$
     Q_L(w)/t^2\ \Longrightarrow\
       \int w\left|\sum_{j=1}^L H(v_j)\,Gv_j\right|^2 .
$$
这是因为 $Q_L(w)$ 是把 $\Phi$ 替成 $\sum_{j\le L}\Phi(v_j)Gv_j$ 后按同一有限维投影的方差定心所得，确定性定心项除以 $t^2$ 后消失。有限和随 $L\to\infty$ 在 $\dot H^1$ 及局部 $L^2$ 中趋于 $H$。结合 (4) 及可数套 $w$，得
$$
                             |H|=P\quad\text{几乎处处}.
                                                                    \tag{5}
$$
故 $n=H/P$ 属于 $H^1_{\rm loc}$，模长为一。若原先各处场方向相同且取正倍数，则 $\mathcal E(P)=A$，单由能量上界已经足以证明 $n$ 恒定。不同方向时留有能量余量，需要下面的符号论证。

## 锚定一处方向

重抽是无场的，$n$ 的律在共同 $O(k)$ 下不变。对任意三枚非负光滑紧支窗 $u,v,w$ 和任意 $s>0$，有限图给出
$$
   \mathbb E\!\left[
      \exp\{s\widetilde X_{1,R}(v)/t\}
           \frac{\widetilde X_{2,R}(u)}t
           \frac{\widetilde X_{2,R}(w)}t\right]\ge0 .
$$
确实给定外部及除第二轴符号外的全部隐藏坐标，第二轴符号是零场铁磁 Ising 图。指数项不使用这些符号。先在固定 $t$ 用 (2) 和磁指数矩，再在大场极限用 (3)，得
$$
                    \mathbb E[e^{s H_1(v)}H_2(u)H_2(w)]\ge0.
$$
三窗可取为任意三点的平滑核再除以 $P$。先用可数稠密中心，再用 (5) 延至全部中心，最后让平滑半径趋零。由 Lebesgue 微分和有界收敛，对几乎所有三元组 $(x,y,z)$ 同时有
$$
                \mathbb E[e^{s n_1(y)}n_2(x)n_2(z)]\ge0
                                      \qquad(s=1,2,\ldots).
$$

在左侧补入一次独立共同 Haar 旋转。固定旋转后 $n(y)$ 的值为 $q$，剩余旋转在 $q^\perp$ 均匀。写 $c_{ij}=n(i)\cdot n(j)$。则第二轴乘积在这一步的条件平均是
$$
     q_2^2 c_{xy}c_{yz}
           +\frac{1-q_2^2}{k-1}\big(c_{xz}-c_{xy}c_{yz}\big).
$$
以权 $e^{s q_1}$ 对均匀的 $q$ 积分并除以该权的均值，送 $s\to\infty$ 即 $q\to e_1$，所以
$$
                \mathbb E c_{xz}\ge\mathbb E[c_{xy}c_{yz}].
$$
由于 $(1-c_{xy})(1-c_{yz})\ge0$，这给出
$$
    d(x,z)=\tfrac12\mathbb E|n(x)-n(z)|^2
                    \le d(x,y)+d(y,z).
                                                                    \tag{6}
$$

## 三角不等式与能量

为能把 (6) 用在共线三点，先对三个位置**分别独立**平滑，得到所有三点上的平滑不等式。对任一固定有限分段，按分段应用后取积分再送平滑度趋零，等价于沿各节点使用 $L^2_{\rm loc}$ 平移连续性。具体地，对任意球 $B$、固定向量 $h$ 和整数 $m$，用平滑不等式连接 $x+j h/m$，$0\le j\le m$，再对 $x\in B$ 积分并去平滑，得
$$
    \int_B d(x,x+h)\,dx
       \le\sum_{j=0}^{m-1}\int_B
                  d(x+jh/m,x+(j+1)h/m)\,dx
       \le \frac{|h|^2}{2m}\mathbb E\int_{B'}|\nabla n|^2 .
$$
$B'$ 是覆盖全部线段的较大球。最后一步用 Sobolev 平移界。$P$ 在 $B'$ 有正下界，而 $\mathcal E(H)\le A$，故右端随 $m\to\infty$ 消失。取可数套球和有理位移即得 $n$ 几乎必为常向量。共同旋转不变性给出方向均匀。

对任意多项式磁窗读数，在有限图的条件均值内可先按共同 Haar 旋转平均。此平均在极限场 $\xi P$ 上取确定值，故由高矩界及条件 Jensen，原条件均值在所有固定有限次平均范数中收敛到该值。这给出 (1) 的条件版本和多份独立重抽。
