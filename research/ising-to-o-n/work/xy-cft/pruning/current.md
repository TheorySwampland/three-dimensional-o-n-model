# 给定任意补图净流后的端荷

**有限图与原格条件推导，待复核。** 对 XY 的[稀疏诱导环](dilute.md)，直接比较一张全图与多个允许重合的子图。以下不使用条件 Ising 振幅。

## 条件特征函数

有限零场自由铁磁 XY 图，边集 $E$，固定两个不同顶点 $u,v$ 的角为零。允许把各端的若干点分别预先接成 $u,v$。取每条无向边的一个方向，按
$$
  e^{J_e\cos\phi}=\sum_{n\in\mathbb Z} I_n(J_e)e^{\mathrm i n\phi}
$$
展开，在各内部点要求净流守恒。得边净流 $I$ 的概率律，权重正比于 $\prod_e I_{I_e}(J_e)$。写 $N$ 为从 $u$ 流出的总荷，$\phi_E(t)=E[e^{\mathrm i tN}]$，$L_E=\operatorname{Var}(N)$。前者就是两端角差为 $t$ 与零的配分之比，严格为正，后者为相对转角曲率。任意保留边集 $D$ 的重算量以下标 $D$ 表示，$p_D$ 为重算后的端荷概率列。

记 $\mathcal F=\sigma(I_e:e\notin D)$。有
$$
     \boxed{\quad
      |\psi(t)|\le\phi_D(t),\qquad
      \psi(t)=E[e^{\mathrm i tN}\mid\mathcal F],\qquad
             \operatorname{Var}(N\mid\mathcal F)\ge L_D .
           \quad}                                                   \tag{1}
$$
这两式对每一份有正概率的补图净流成立。确实内点的守恒条件在 $D$ 上变成固定的整数荷表 $P$。在 $D$ 的角差为 $t$ 的图上插入相应字符，记归一期望为 $C_t(P)$，荷的正负按抵消补图散度选定。补图在 $u$ 的净荷记为 $a$。则
$$
               \psi(t)=e^{\mathrm i t a}\phi_D(t)\,
                              \frac{C_t(P)}{C_0(P)}.
$$
分母因给定资料可实现而为正，按[任意整数荷的全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)即有首式。在零点比较两侧模平方的二阶导数，得条件方差界。同一推导把端荷换成全部边净流的任意实线性和也成立，$\phi_D$ 使用相应边偏移。特别有
$$
      E\big|E[N\mid\mathcal F]\big|^2\le L_E-L_D .
$$

## 零荷概率靠近时

令 $\widehat p(n)=\Pr(N=n\mid\mathcal F)$，$\delta=p_D(0)-p_E(0)$。由 (1)，
$$
    \boxed{\quad
       E\sum_{n\in\mathbb Z}|\widehat p(n)-p_D(n)|^2\le2\delta .
          \quad}                                                    \tag{2}
$$
确实 $\phi_E(t)\le\phi_D(t)\le1$，故
$$
    E|\psi(t)-\phi_D(t)|^2
       \le 2\phi_D(t)(\phi_D(t)-\phi_E(t))
       \le 2(\phi_D(t)-\phi_E(t)).
$$
对 $t$ 用均匀测度积分即得。若 $L_E\le C$，任一整数 $K\ge1$ 有
$$
    E\|\widehat p-p_D\|_1
       \le \sqrt{2(2K+1)\delta}+2C/K^2 .
                                                                    \tag{3}
$$
这里两份尾部按方差上盖，$L_D\le L_E$ 由 (1) 即知。故 $\delta\to0$ 时端荷与补图全部净流的联合律趋近于两边缘的乘积，按总变差计。还可将全部有向 Poisson 重数作为补图资料，因给定这些数后对 $D$ 的条件只涉及同一副净散度。

## 稀疏图的饱和列

取三维 $\beta_\chi$ 下的最近邻自由 XY，假设 W、H。由[稀疏诱导环 (1)](dilute.md)，若 U 失效，就有体积分数趋零、两壳接线曲率有固定正下界的图列。在这样的反设下能同时让许多图接近 (2) 的等号情形。

对 $0\le t<1/4$ 定义
$$
      A_l(t)=\{x:\lfloor(4+t)l\rfloor<|x|_\infty
                              <\lfloor(5-t)l\rfloor\}.
$$
两端整壳分别接线。给定 $D\subset A_l(t)$，只保留 $D$ 和两壳的诱导图，记 $b_l(t,D)=1-p_D(0)$。此处用顶点集标识保留的边。令
$$
      b(t)=\lim_{\epsilon\downarrow0}\limsup_{l\to\infty}
            \max_{|D|\le\epsilon l^3} b_l(t,D).
$$
在固定 $l$ 上固定角差的配分比按[相位比较](../../lee/phase/rayleigh.md#任意偏移的比较)随增边只减，故 $b_l$ 随增边只增。缩短环时把两壳外的相应点分别锁到原端，删去自环，即见 $b(t)$ 不减。又 $b(0)>0$，因为相对角曲率为 $L$ 时[相对角零点乘积 (3)](../../lee/phase/angle.md#相对转角的零点)给 $\phi(\theta)\le e^{-L(1-\cos\theta)}$。整段 $t$ 上 H 一致上盖曲率。

存在 $l_n\to\infty$、固定 $t$ 和 $\eta_n\downarrow0$、一族 $A_{l_n}(t+\eta_n)$ 内的随机诱导子图 $D_n$，使
$$
 \begin{gathered}
        \sup_i\Pr(i\in D_n)\longrightarrow0,\qquad
                 b_{l_n}(t+\eta_n,D_n)\longrightarrow b(t)>0 .
 \end{gathered}                                                     \tag{4}
$$
后一个极限对每份实现一致。还可令 $m_n\to\infty$，对任取至多 $m_n$ 份实现，将其并集取诱导图 $E_n$，都有
$$
   \sup_{D_n\text{ 属于所选各份}}
        \big[p_{D_n}(0)-p_{E_n}(0)\big]\longrightarrow0 .
                                                                    \tag{5}
$$
因而在这一共同图上，$N$ 与任一所选图之外的全部净流有 (3) 的渐近独立性。

构造时选 $b$ 的连续点 $t\in(0,1/4)$，随后取 $\eta_n\downarrow0$，$t+\eta_n<1/4$，以及任意 $m_n\to\infty$。由定义，可先取 $\delta_n\downarrow0$ 使在 $t+\eta_n$ 处体积至多 $\delta_n l^3$ 的上极限不超过 $b(t+\eta_n)+1/n$。再在 $t$ 处取任意大的 $l=l_n$ 和一份图 $D$，要求
$$
          |D|/l^3\le\min(\delta_n/m_n,\eta_n^3/n),\qquad
                         b_l(t,D)\ge b(t)-1/n.
$$
同时取 $l$ 充分大，使前述 $t+\eta_n$ 的体积限制下其上界为 $b(t+\eta_n)+2/n$，且 $\eta_n l\ge100$。把 $D$ 平移一个在半径 $\lfloor\eta_n l/4\rfloor$ 盒中均匀的向量，截到较短的环。由[平移再截取](dilute.md#平移并收短环)的接线比较，每份的 $b_l$ 都至少是原值，逐点入图概率至多 $C/n$。至多 $m_n$ 份的并集仍在 $\delta_n l^3$ 内。上述夹逼给出 (4)、(5)。若另补任意一些边，只要属于同一较短环且所用顶点合计不超过 $\delta_n l^3$，同一证明亦适用。

(5) 只给出对每一份子图的补图分别独立，不给出对这些补图联合的独立性。跨过两壳的整条净流可以由各补图的联合资料恢复。直接把 $N$ 在端壳分成若干段求和时，各段可能有大量回返项，(3) 对任意有界测试的估计尚不足以如此拆分。
