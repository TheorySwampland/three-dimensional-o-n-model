# 合并任意真子块内的强磁轮廓

**研究推导，待复核。** 这里把[两轴扭角](torsion.md)的方向合并步骤扩到任意有限个隐藏分量。一个关键是合并可以在已经改变了的资料律下继续。更换一次源以后，与相应高斯平移的资料律之间只多 $o(t^2)$ 的熵。此性质可逐步传递。允许零集和涡旋，不要求辐角有全局提升。

## 共同的条件律极限

取三维最近邻单位球面、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$、W 和可积纪录的纯牛顿平台。按[两轴扭角](torsion.md#设定)的单位。写
$$
       G(x)=|x|^{-1},\qquad \mathcal L=-\Delta/(4\pi),\qquad
       \|F\|^2=\mathcal E(F)=\frac1{4\pi}\int|\nabla F|^2 ,
$$
内积 $(F,H)$ 取同一能量的极化。所有轮廓均取实向量值的 $\dot H^1(\mathbb R^3)$，维数由所用的分量组指定。

在有限偶周期图上，对每个非空真子集 $I\subset\{1,\ldots,N\}$ 隐藏其中各轴，以其余所有轴的真实格点坐标为资料。先把热力学和格距极限同时组织如下。在一列可数的实光滑紧支磁窗上取全部磁轴及其给定每一种资料以后的条件分布的联合弱极限。窗取足够稠密，亦包含所需的各固定可数套测试。
此处磁轴的联合律紧，故随机条件分布也紧。事实上可用一列确定紧集把期望尾质量压到 $2^{-2j}$，再要求每一项尾质量至多 $2^{-j}$。在任一共同子极限上，原律记为 $\mu$，磁场 $\Phi$ 是 $N$ 份独立中心牛顿场，随机条件分布记为 $K_I$。令
$$
       \mathcal H_I=\sigma\big((\Phi_a)_{a\notin I},
                                  K_J:\ I\subseteq J\subsetneq\{1,\dots,N\}\big).
$$
则 $K_I$ 是给定 $\mathcal H_I$ 后的真实磁场条件分布，且
$I\subset J$ 时 $\mathcal H_I\supset\mathcal H_J$。前一断言只需对有界连续柱测试从有限图传递条件平均的积分等式，其中每个 $K_J$ 的有限图版本都由第 $I$ 份资料确定。

对 $F\in\dot H^1$ 写 $\mathsf X(F)=\Phi(\mathcal L F)$，先对光滑磁窗再由等距完备化，
$\mathbb E_\mu \mathsf X(F)\mathsf X(H)=(F,H)$。下列两点同时成立。

* 对每个实光滑紧支 $w$，$B_I(w)=\sum_{a\in I}{:}\Phi_a^2{:}(w)$ 是 $\mathcal H_I$ 可测的。由[块的总平方恢复](../thickness/square.md#总平方半径为一时)，用有限个磁窗的平方作点分裂后，其在原图上给定外轴的条件误差在去平滑后趋零。固定有限逼近的条件误差可传给 $K_I$，用磁高矩处理截断，再去平滑即可。
* 当 $I$ 恰为一对轴时，取 $w\ge0$ 有界紧支，$n$ 为可测的单位复数值函数，用复数记这两轴的实向量。令 $z_j=w n^j$，$j=0,1,2$。记 $T_j$ 为用 $K_I$ 积分两轴外场 $\exp(\Phi(z_j))$ 的配分，则逐份资料
  $$
                          T_1^4\le T_2 T_0^3.                         \tag{1}
  $$
  确实先在有限图用[两份圆周的比较](torsion.md#两份圆周)。对光滑窗取极限，实指数矩用高阶界截断即可。一般 $w,n$ 可将 $w$ 及 $n$ 的一份有界可测实辐角在固定大球内作平滑，保持一致有界和非负的 $w$，在 $L^{6/5}$ 逼近这三份磁窗。高斯指数在磁范数收敛下有所有固定阶矩收敛，故可传递 (1)。这里只对任意预定的可数套参数要求几乎处处同时成立。

下文在每一份这样的共同极限中作 $t\to\infty$。各估计也允许沿 $t$ 改换共同极限，因为只用确定的高斯边缘、上述可测性和 (1)。

## 结论

固定 $I$。允许先按 $\mathcal H_I$ 可测的正权改变底律，只要保持隐藏磁场的无条件分布为独立中心牛顿场。下文仍用 $\mu$ 表这样的底律。例如可在外部各轴作任意依赖 $t$ 的确定高斯平移。对支在 $I$ 内的轮廓 $F$ 定义
$$
       d\mu_F=e^{t\mathsf X(F)-t^2\|F\|^2/2}\,d\mu,\quad
       Q_F=\mu_F|_{\mathcal H_I},\qquad
       A_I(F)=t^{-2}\log K_I\!\left(e^{t\mathsf X(F)}\right).
$$
这里 $A_I$ 的参数是磁场的**轮廓**，对应于[两轴扭角](torsion.md)中以 $\mathcal LF$ 为参数的对数配分。记 $\mathsf D$ 为相对熵，$Q$ 为任意一列资料律。若 $F$ 固定，
$$
                     \mathsf D(Q\mid Q_F)=o(t^2),
$$
则对 $I$ 内任意一对轴，把这对的轮廓 $(f,g)$ 改为 $(\sqrt{f^2+g^2},0)$，保持其余轮廓不变，所得 $F'$ 满足
$$
                    \boxed{\quad\mathsf D(Q\mid Q_{F'})=o(t^2).\quad}  \tag{2}
$$
可任意多次使用 (2)，次数不随 $t$ 变化。

因而对 $P=|F|$ 有
$$
 \boxed{\begin{aligned}
       t^{-2}\mathsf D(Q\mid Q_0)&\longrightarrow \tfrac12\|P\|^2,\\
       \mathbb E_Q A_I(F)&\longrightarrow\tfrac12(\|F\|^2+\|P\|^2),\\
       \limsup_{t\to\infty}\mathbb E_Q A_I(U)
            &\le \sup_{|H|=P}
                    \left((U,H)-\tfrac12\|H\|^2+\tfrac12\|P\|^2\right)
                       \qquad(U\in\dot H^1).
 \end{aligned}}                                                      \tag{3}
$$
这些结论不需要 $P$ 有正下界，也不需要开集 $\{P>0\}$ 连通。在 $|I|=1$ 时 (3) 不用逐对合并，也仍成立。

在 $Q$ 满足熵假设的前提下，(3) 后两行也给出依 $Q$ 概率的等式和单侧界。确实若限制到任一 $Q$ 概率有正下界的事件再归一，熵假设仍成立，由二值分组的熵链式法则即可。对于 $Q=Q_F$，这些读数在 $Q_F$ 下还有所有固定阶的一致矩上界，由实指数矩和密度二阶矩即可。

## 有界熵下的轮廓

考虑任意全图律 $\nu$ 使 $\mathsf D(\nu\mid\mu)\le Ct^2$，下文只看隐藏轴。沿子列取可数稠密能量测试的 $\mathsf X(U)/t$ 的弱极限。对任一固定 $U$，熵变分下界用于
$\mathsf X(U)^2/(4\|U\|^2)$ 给出这些读数的二阶矩界。因此同时有紧性和一阶矩收敛。极限几乎必可写成 $(U,H)$，其中 $H$ 是随机的有限能量轮廓，且有
$$
       \tfrac12\mathbb E\|H\|^2
                     \le\liminf t^{-2}\mathsf D(\nu\mid\mu).
                                                                    \tag{4}
$$
确实在能量空间任选可数正交基 $U_j$，对固定 $L$ 及 $0<c<1$，对测试 $\frac c2\sum_{j\le L}\mathsf X(U_j)^2$ 用熵变分下界，其指数在 $\mu$ 下有固定均值。先取极限，再送 $c\uparrow1$ 和 $L\to\infty$ 即得。基之外的任何测试可由前述二阶矩界作能量逼近。在同一极限中还有
$$
                    B_I(w)/t^2\ \Longrightarrow\ \int w|H|^2 .
                                                                    \tag{5}
$$
具体地，将 $B_I(w)$ 换为它在前 $L$ 个高斯坐标上的条件均值。无场误差是标准差 $\epsilon_L\to0$ 的二阶混沌，除以 $\epsilon_L$ 后有一致的小实绝对指数矩，见[长度约束](align.md#长度约束)。
故熵变分下界使误差除 $t^2$ 在 $\nu$ 下的绝对均值至多 $C'\epsilon_L$。固定 $L$ 时得到极限 $\int w|\sum_{j\le L}(H,U_j)U_j|^2$，再用能量收敛蕴含局部 $L^2$ 收敛，得到 (5)。

特别地，若 $\mathsf D(\nu\mid\mu_U)=o(t^2)$，则
$$
           H=U,\qquad t^{-2}\mathsf D(\nu\mid\mu)
                                  \longrightarrow\tfrac12\|U\|^2 .
                                                                    \tag{6}
$$
这是因为以 $\mu_U$ 为参考的熵变分给
$|\mathbb E_\nu\mathsf X(V)-t(V,U)|\le\|V\|\sqrt{2\mathsf D(\nu\mid\mu_U)}$。
以两份高斯平移之比换算熵得到第二式，用 (4) 及 $\mathbb E H=U$ 得第一式。

## 只换条件律

对任意固定 $U$，记 $\nu_U$ 为先抽资料 $Q$，再用 $\mu_U$ 的条件律补全，即
$$
        \frac{d\nu_U}{d\mu}
              =\frac{dQ}{dQ_0}\exp(t\mathsf X(U)-t^2 A_I(U)).
$$
在 $U=F$ 处由熵假设可用 (6)，故 $t^{-2}\mathsf D(Q\mid Q_0)$ 有界。对其余固定 $U$，$\mathsf D(\nu_U\mid\mu)=O_U(t^2)$ 也成立。
确实给定资料的无场律反号对称，故 $A_I(U)\ge0$。直接用条件熵公式，
$$
    \mathsf D(\nu_U\mid\mu)=
          \mathsf D(Q\mid Q_0)+
        t\mathbb E_{\nu_U}\mathsf X(U)-t^2\mathbb E_Q A_I(U).
                                                                    \tag{7}
$$
第二项有限且至多 $O_U(t^2)$，因为条件下 $t\mathsf X(U)$ 的均值由实配分凸性至多为 $t^2[A_I(2U)-A_I(U)]$，而
$$
       t^2\mathbb E_Q A_I(2U)
                \le \mathsf D(Q\mid Q_0)+2t^2\|U\|^2
$$
由熵变分即可。由于资料相同且 (5) 左侧可测，在各 $\nu_U$ 下的任一极限都有 $|H|=P$。以 (7) 在 $U$ 及 $F$ 作差，由 (4)、(6) 得
$$
  \limsup \mathbb E_Q[A_I(U)-A_I(F)]
              \le\sup_{|H|=P}
                 \{(U,H)-\tfrac12\|H\|^2\}-\tfrac12\|F\|^2.
                                                                    \tag{8}
$$
还可直接用给定资料后的配分凸性，得
$$
        \mathbb E_Q[A_I(U)-A_I(V)]
                            \ge \mathbb E_{\nu_V}\mathsf X(U-V)/t.
                                                                    \tag{9}
$$

## 两轴合并

先取 $|I|=2$，记 $F=P n$，$P=0$ 处任取单位复数 $n$。下列三个轮廓在 $\dot H^1$ 内，
$$
       F_j=P n^j,\qquad
           \|F_j\|^2=\|P\|^2+j^2D,\qquad
               D=\|F\|^2-\|P\|^2,\qquad j=0,1,2.
$$
确实 $v\mapsto|v|(v/|v|)^j$ 在零点补零为 Lipschitz 映射。非零处径向导数长度不变、切向导数长度乘 $j$，两者仍垂直。零集上各分量的弱梯度几乎处处为零。

固定非负光滑紧支 $w_L$，在半径 $L$ 球内取一，置
$$
         U_j=G(\lambda w_L n^j),\quad M_L=\int w_L P,\qquad
         C_j=\mathbb E_Q[A_I(U_j)-A_I(F)]-\lambda M_L+\|F\|^2 .
$$
在 $t\to\infty$ 后先送 $\lambda\to\infty$，再送 $L\to\infty$。由 (8)，
$$
    C_j\le \tfrac12\|F\|^2-
          \inf_{|H|=P}\Big\{\tfrac12\|H\|^2+
                       \lambda\int w_L(P-H\cdot n^j)\Big\}+o_t(1).
$$
下确界最后趋于 $\|F_j\|^2/2$，因为可用 $F_j$ 测试，反向则用近优列在能量下的弱紧性与局部 $L^2$ 紧性，罚项迫使极限在各球上等于 $F_j$。所以 $C_j\le(1-j^2)D/2+o(1)$。由 (9) 取 $V=F$ 和 (6)，有 $C_1\ge-o_t(1)$。而 (1) 给出 $C_2+3C_0\ge4C_1$。故三项同时取等，特别 $C_0\to D/2$。

为把取等传给资料律，先看 $\nu_{U_0}$ 的任一极限 $H$。由 (7) 在 $U_0$ 和 $F$ 的差及 (4)、(6)，沿 $C_0$ 取极限的子列，
$$
   \lim C_0\le \tfrac12\|F\|^2-
       \mathbb E\Big[\tfrac12\|H\|^2+
                         \lambda\int w_L(P-H_1)\Big].
$$
由于 $|H|=P$，$\|H\|^2\ge\|P\|^2$。故在后两次极限下，右边的平均能量趋于 $\|P\|^2/2$，罚项趋零。结合 $|H-F_0|^2=2P(P-H_1)$ 和 $P\in L^2_{\rm loc}$，得 $H\to F_0$ 于局部平均 $L^2$。确实先在 $P$ 有界处用罚项，剩余由 $4P^2$ 控制。平均能量有界，故 $\mathbb E(F_0,H)\to\|F_0\|^2$，可先用紧支磁窗逼近 $F_0$ 的能量测试。

再用 (9) 取 $U=F_0,V=U_0$。在每个固定 $L,\lambda$ 的 $t$ 极限中，$\mathbb E(U_0,H)\le\lambda M_L$。因此
$$
     \liminf_t\mathbb E_Q[A_I(F_0)-A_I(F)]
          \ge D/2-\|F\|^2+\|F_0\|^2
          =\tfrac12(\|F_0\|^2-\|F\|^2).
$$
用 $dQ_V/dQ_0=\exp\{t^2[A_I(V)-\|V\|^2/2]\}$，这就给出 (2)。

## 投回原来的资料

对一般 $I$，选一对 $J\subseteq I$。用 $\nu_F$ 补全 $Q$，再看它在更细的 $\mathcal H_J$ 上的边缘 $\widetilde Q$。由熵的投影单调性，
$$
         \mathsf D(\widetilde Q\mid\mu_F|_{\mathcal H_J})
                    \le\mathsf D(\nu_F\mid\mu_F)
                    =\mathsf D(Q\mid Q_F)=o(t^2).
$$
在两轴论证中，以先将 $I\setminus J$ 上的轮廓平移 $t F_{I\setminus J}$ 为底律。此改变及一般底律相对原律的密度均为 $\mathcal H_J$ 可测，因为 $\mathcal H_I\subseteq\mathcal H_J$。这不改变该对轴的条件律，且这对磁场的高斯边缘不变，由 $I$ 内全部磁场的独立性即可。因此两轴结论给出
$\mathsf D(\widetilde Q\mid\mu_{F'}|_{\mathcal H_J})=o(t^2)$，再投回 $\mathcal H_I$ 即得 (2)。

依次合并后得到仅剩一轴的轮廓 $\bar F$，满足 $\|\bar F\|^2=\|P\|^2$。只有一轴时保留原轮廓，仍有此式。将 (6) 用于 $\nu_{\bar F}$ 再投影，给出 (3) 首行的上界。下界对 $\nu_0$ 用 (4) 和 $|H|=P$，注意 $\mathsf D(\nu_0\mid\mu)=\mathsf D(Q\mid Q_0)$。后两行由资料密度公式及 (8) 得到。
