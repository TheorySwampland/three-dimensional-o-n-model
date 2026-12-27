# 每个大自旋具备全秩的负偏移谱窗

**研究推导，待复核。** 取[扭度变换](transform.md)的正测度 $\mu_l$、$\tau_n=6+2n$ 与 $p_{l,n},p_n,\alpha_n,\beta_n$。全部双标记保留，$X$ 在与 $l$ 奇偶匹配的矩阵空间中取单位向量。以下误差在本共形场内对 $X$ 一致。每个固定 $n\ge0$，取 $0<a<1$，记 $I_n=(\tau_n-a,\tau_n+a)$。存在 $\gamma>0$ 使
$$
 \boxed{\begin{aligned}
    \mu_l(I_n)&=p_{l,n}+\alpha_n/l+O(l^{-1-\gamma}),\\
    \int_{I_n}(\tau-\tau_n)\,d\mu_l&=-\beta_n/l+O(l^{-1-\gamma}),\\
    \int_{I_n}(\tau-\tau_n)^2\,d\mu_l&=O(l^{-1-\gamma}).
 \end{aligned}}                                                     \tag{1}
$$
这是真实谱窗的三个矩。特别，首窗的加权中心为
$$
                 6-\frac{135}{2\pi^3 C_T}\frac1l+o(l^{-1}).
                                                                    \tag{2}
$$
对任意固定 $0<c<\beta_n/p_n$ 和 $0<\gamma'<\min(\gamma,1)$，一切充分大的相应 $l$ 上，
$$
       \boxed{\qquad
       \tau_n-l^{-\gamma'}<\lambda-l<\tau_n-c/l
                  \qquad}                                         \tag{3}
$$
内的双点投影在偶自旋分离 $\operatorname{Sym}^2 E$，在奇自旋分离 $\bigwedge^2 E$。取 $A,B$ 两枚独立标记时，至少分别需要三份偶自旋及一份奇自旋的带内多重空间。这里**尚计入后裔**，(2) 也不是初级扭度的单个本征值公式。

## 随 $l$ 缓慢增加的双零多项式

把 $r_0$ 取到足够小，使[扭度变换 (1)](transform.md)右边按 $n$ 绝对可和并留出正余量。置 $y=e^{-\tau},\ y_j=e^{-\tau_j}$。对固定 $n$ 取 $N>n$，令
$$
   P_N(y)=\prod_{0\le j\le N}(y-y_j)^2,\qquad
   Q_N(y)=\prod_{\substack{0\le j\le N\\j\ne n}}
                       \frac{(y-y_j)^2}{(y_n-y_j)^2}.
$$
用的三个测试是 $R=P_N,Q_N,(y-y_n)Q_N$。写 $g(\tau)=r_0^\tau R(e^{-\tau})$。它们的多项式系数绝对和至多 $e^{C_n N}$，因为 $|y_n-y_j|$ 对 $j\ne n$ 有固定正下界。于是将[变换公式](transform.md)用在 $r_0 e^{-k}$，$0\le k\le2N+2$，按系数组合得
$$
 \begin{split}
      \int g\,d\mu_l
          &=\sum_{j\ge0}
              \{(p_{l,j}+\alpha_j/l)g(\tau_j)
                                   -(\beta_j/l) g'(\tau_j)\}\\
          &\qquad+ O(l^{-1-\kappa} e^{C_n' N}).
 \end{split}                                                       \tag{4}
$$
每个 $j\le N$ 除至多指定的 $n$ 外，函数和一阶导数皆零。大于 $N$ 的项共同为 $O(e^{-c_0 N^2})$。事实上在 $0<y\le y_{N+1}$，两个乘积中每个 $j$ 的分子至多 $y_j^2$，其中 $\prod_{j=0}^N y_j^2=e^{-2\sum_{j=0}^N(6+2j)}$。漏掉固定的第 $n$ 项及分母代价至多 $e^{C_n N}$。作一次 $y\partial_y$ 至多再付 $C(N+1)$，因为 $y/(y_j-y)\le C$。

取 $N=\lceil M\sqrt{\log l}\rceil$，$M$ 为充分大的固定数。则两类误差合计至多 $O(l^{-1-\kappa+o(1)})$。这个选法同时用到了等间距的 $\tau_j$ 和变换误差对小 $r$ 的多项式代价。

## 由正测度回到截断窗

先用 $P_N$，得到 $\int r_0^\tau P_N\,d\mu_l=O(l^{-1-\kappa+o(1)})$。在任何固定 $[1,T]$ 上，
$$
      P_N(e^{-\tau})\ge
           e^{-C_T' N}\operatorname{dist}
                      (\tau,\{\tau_j:j\ge0\})^2 .
$$
只须单独留出靠近此区间的有限个根，其余因子都有固定正下界。由正性得到
$$
       \int_{[1,T]}\operatorname{dist}(\tau,\{\tau_j\})^2\,d\mu_l
                                   =O_T(l^{-1-\kappa+o(1)}).        \tag{5}
$$
特别，(1) 的第三式成立。

再用 $Q_N$ 和 $(y-y_n)Q_N$。在 $I_n$ 外二者绝对值至多 $e^{C_{n,a}N}P_N$，因为 $|y-y_n|$ 有固定正下界。故 (4) 左侧可限到 $I_n$。在该窗内将 $g$ 在 $\tau_n$ 展到一次，二阶导数至多 $e^{C_{n,a}'N}$，按 (5) 余项可吸收。于是
$$
  g(\tau_n)\{\mu_l(I_n)-p_{l,n}-\alpha_n/l\}
     +g'(\tau_n)\left\{\int_{I_n}(\tau-\tau_n)d\mu_l+\beta_n/l\right\}
                   =O(l^{-1-\kappa+o(1)}).
$$
两行的矩阵为三角阵，对角元分别是 $r_0^{\tau_n}$ 与 $-y_n r_0^{\tau_n}$，逆的代价至多 $e^{C_n N}$。取任意 $0<\gamma<\kappa$ 即证 (1)。由[变换系数 (2)](transform.md)，$\beta_0/p_0=135/(2\pi^3 C_T)$，从而有 (2)。

最后，$|\tau-\tau_n|\ge l^{-\gamma'}$ 在固定窗内对一阶绝对矩的贡献至多 $O(l^{-1-\gamma+\gamma'})$。若在 (3) 没有任何质量，余下的负偏移至多贡献 $c(p_n+o(1))/l$，与 (1) 第二式矛盾。事实上同一估计给出 (3) 内的质量至少 $(\beta_n-cp_n+o(1))l^{-1+\gamma'}$。这一正下界对所有允许的单位 $X$ 一致，故联合投影为单射，得到所述秩。
