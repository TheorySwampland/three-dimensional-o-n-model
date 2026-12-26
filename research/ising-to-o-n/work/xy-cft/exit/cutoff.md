# 平移锥只积分到有限半径

**研究推导，待复核。** [三维平移锥](../isolation/cone.md#三个欧氏顶点)的一份应用涉及基场和邻场两张真表。探针在基场可以消去整个低能谱带，在邻场上不能先这样假设。增加一枚共同的空间截断后，边界误差只需远距配对比距离的负二次幂衰减更快。两端反号偶谱下界已经足够。

## 有界域恒等式

给定光滑形式 $\beta_I(a)$，$a\in\mathbb R^3$，$0\le |I|\le3$，满足 $d\beta_I=\sum_j\beta_{jI}$，对编号交错。$I$ 空时 $\beta_\varnothing$ 是函数。$\Gamma_I$ 为以 $v_i$ 作边的正锥，按表中顺序定向。沿用[立体角 $\Omega_I$](../isolation/cone.md#三个欧氏顶点)。令 $\chi_T(a)=\chi(a/T)$，$\chi$ 为径向光滑函数，在单位球为一，在二倍球外为零。记 $e$ 是球面均匀方向，$\Gamma_{eI}$ 把 $e$ 放在全部 $v_i$ 之前。则
$$
 \boxed{\begin{split}
    \beta_\varnothing(0)=&
       -\sum_{k=1}^3\frac1{k!}\sum_{|I|=k}
                              \int_{\Gamma_I}\chi_T\beta_I
       +\frac1{3!}\sum_{|I|=3}\frac{\Omega_I}{4\pi}
                              \int_{\mathbb R^3}\chi_T\beta_I\\
      &-\sum_{k=0}^2\frac1{k!}\sum_{|I|=k}
                  \mathbb E_e\int_{\Gamma_{eI}}d\chi_T\wedge\beta_I .
   \end{split}}                                                    \tag{1}
$$
所有锥先取一般位置。各式作为欧氏截面体积积分，估计无需顶点张角的下界。

对 $0\le k\le2$ 计算 $\int_{\Gamma_{eI}}d(\chi_T\beta_I)$。$k=0$ 的边界给 $-\beta_\varnothing(0)$。$k=1,2$ 时去首向量的面给 $-\int_{\Gamma_I}\chi_T\beta_I$，去第 $s$ 个 $v$ 的面给 $(-1)^{s+1}\int_{\Gamma_{e,I\setminus s}}\chi_T\beta_I$。后者按编号交错求和，与前一阶的 $\sum_j\beta_{jI'}$ 项相消。最高阶剩下的三条锥为
$$
          \Gamma_{ejk}-\Gamma_{eik}+\Gamma_{eij}
             =\Gamma_{ijk}-n(e,i,j,k)[\mathbb R^3].
$$
这是四面体边界沿径向投影到单位二球的度数公式。$n$ 只在 $-e$ 属于三个 $v$ 的正锥时为 $\operatorname{sgn}\det(v_i,v_j,v_k)$，其余为零，故平均给 $\Omega_{ijk}/(4\pi)$。这证明 (1)。有零角时可按同一列一般位置极限，只须在局部非跨心元组上取明确极限，误差项按绝对值界。

## 为什么两端的偶谱足够

在[反演接合](globe.md)的终表用 $\epsilon$ 作物理宽度。全部真信号都在 $B_{R_0}$，$R_0=C\epsilon^{-3}$。取[二阶配对](factor.md)两份真实律中的任一份，令
$$
             \beta_I(a)=\operatorname{Cov}(\alpha_I(a),F),
$$
$\alpha_I$ 是将 $\ell$ 换成相应 $A_p,A_q$ 后对全部磁窗共同平移 $a$ 的[分块形式](stokes.md#分块外微分)。$F$ 只读 $B_{Cm}$ 内真场，反号偶。报告噪声保持不变，配对前先积噪声。则 (1) 适用。设 $H(p,q)\le C D\epsilon^{-12}$。在真实律下，$\ell$ 的任一固定阶导数有一致的任意固定高矩，且其二阶范数至多 $C_\delta (D\epsilon^{-12})^{1-\delta}$，由[有限差分插值](turn.md#混合导数的局部版本)。故包括至多两个平移速度在内有
$$
              \|\alpha_I(a)\|_2\le C_\delta D^{1-\delta}\epsilon^{-14},
                        \qquad |I|\le2 .
$$
这里只取形式在单位向量上的分量。每一平移速度至多支付 $C/\epsilon$，用 Hölder 前把导数阶数略高于二，损失仍可任意小。真表密度对内部同时反号不变，所以积噪后的各分量为偶变量。

设 $q_0>1$ 是两场的中心化偶谱下界，可取两场较小的 $2\Delta$。在 $T\le|a|\le 2T$，$T>10(R_0+Cm)$，由两端各自的径向传播及嵌入，
$$
        |\beta_I(a)|\le
             C_\delta D^{1-\delta}\epsilon^{-14}
                     \|F\|_2 \left(\frac{CmR_0}{T^2}\right)^{q_0}.
$$
于是 (1) 末行至多
$$
               C_\delta D^{1-\delta}\|F\|_2\,
                        \epsilon^{-26}(Cm R_0)^{q_0}T^{2-2q_0}.     \tag{2}
$$
这里盒中格数 $O(\epsilon^{-6})$，最多用两次，锥的 $k+1$ 维截面体积为 $O(T^{k+1})$，$d\chi_T$ 另付 $C/T$。固定共同的 $q_0>1$ 后先取 $T=\epsilon^{-C_0}$，使 $(2q_0-2)C_0>60$。若 $m\le\epsilon^{-1/20}$，$D=\epsilon^K$，再取 $K\delta<1$，即有严格幂增益。对两张表分别使用 (2) 只需测试的真实二阶范数，未要求邻场有任何低能消去。

其余锥和立体角项此时只积分到 $2T$，可以先按多项式计数使用[两个远根](distant.md)和[局部事件](factor.md)。只有换成基场的局部规则并配对消去低谱的测试之后，才将那些绝对可积的项延伸到全空间。
