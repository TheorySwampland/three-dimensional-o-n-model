# 取正子算子与读出镜面上的净荷

研究推导，待复核。沿用[镜面的和差矩阵](cut.md)。记 $\mathcal W(u,\Omega)$ 为该文的双线性重排 $X$，$R_i$ 为 $\ell^2(E_1)$ 上的反射 $s\mapsto 2e_i-s$，这里 $e_i$ 是在 $i$ 放一单位荷。$\langle\cdot,\cdot\rangle$ 对算子取 Hilbert–Schmidt 内积。

## 各点分别作正算子比较

任取一组 $Y_i$ 满足
$$
            0\preceq Y_i\preceq X,\qquad R_iY_i=Y_i .
$$
不同 $i$ 不必一起被 $X$ 支配。则
$$
           \boxed{\qquad
            H_D\ge\sum_i\|Y_i\|_{\rm HS}^2.
                  \qquad}                                          \tag{1}
$$
确实 $D_i$ 在 $R_i$ 的不变子空间中的压缩等于一。故
$$
 \operatorname{tr}(D_i X D_i X)
       \ \ge\ \operatorname{tr}(D_i Y_i D_i X)
       \ \ge\ \operatorname{tr}(D_i Y_i D_i Y_i)
       =\operatorname{tr}(Y_i^2).
$$
两次分别用正算子的迹内积非负。可先把 $D_i$ 改为 $1+\max(-k,\min(k,D_i-1))$，压缩恒等式仍成立。由[绝对迹收敛](cut.md#边界-fourier-表)送 $k$ 到无穷即可。更一般地，可以把右端取为 $X$ 支配的最大一个这种 $Y_i$，即
$$
    Y_i^{\max}=X^{1/2}\Pi_i X^{1/2},\qquad
           \Pi_i=\operatorname{Proj}_{\ker((I-R_i)X^{1/2})}.
$$
为证最大性，若 $Y\preceq X$，由 $\|Y^{1/2}v\|\le\|X^{1/2}v\|$ 得 $Y^{1/2}=C X^{1/2}$，$C$ 为收缩，取伴随又得 $Y^{1/2}=X^{1/2}C^*$。于是 $R_iY=Y$ 时 $C^*$ 的值域在所给的核内。

## 用削弱半图产生正子算子

在半图内逐边削弱，取无插入配分的非负 Fourier 表 $v$，除以自身二范数。允许有限多个这样的表混合。记 $S_i v(n)=v(n-e_i)$，定义
$$
                L_i(v)=\mathcal W(S_i v,v).
$$
该矩阵半正定，因为它是无插入时的和差矩阵在两指标上各平移 $e_i$。且 $R_iL_i(v)=L_i(v)$，因为未平移前，指标 $s$ 反号只使两份 $v$ 交换并各自反号。令 $Y_i$ 是这些矩阵的非负线性组合。此时
$$
 \begin{aligned}
  \Big\|\sum_i Y_i\Big\|_{\rm HS}^2
                          &\le\|G_{DD}\|\sum_i\|Y_i\|_{\rm HS}^2,\\
  \langle X,Y_i\rangle&\le a_i\|Y_i\|_{\rm HS},
            \qquad a_i=\langle u,S_i\Omega\rangle .                  \tag{2}
 \end{aligned}
$$
第一式中 $\|G_{DD}\|$ 为原图同层二点的算子范数。因为
$$
   \langle L_i(v),L_j(v')\rangle
       =G_{v,v'}(i,j)\langle v,v'\rangle^2 ,
$$
$G_{v,v'}$ 为两种削弱图粘合后的真空二点，按 Ginibre 逐点不超过 $G_{DD}$。$i=j$ 时前因子等于一。对混合系数求和后，$\langle v,v'\rangle^2$ 的总和用其为 Gram 核及 Cauchy 即得第一式。对第二式，有限图中
$$
       \frac{\langle u,S_i v\rangle}{\langle\Omega,v\rangle}
        =\frac{G_{\Omega,v}(x,i)}{\sqrt{G(x,x^*)}}\le a_i .
$$
再乘 $\langle\Omega,v\rangle^2$ 并按混合求和，右侧等于 $a_i\langle L_i(\Omega),Y_i\rangle$。$\|L_i(\Omega)\|_{\rm HS}=1$ 给出第二式。

因此对 $\langle X,\sum_i Y_i\rangle\ge c$ 的这类正算子，若每一份分别满足 $Y_i\preceq C X$，则
$$
             H_D\ge\frac{c^2}{C^2\|G_{DD}\|}.                        \tag{3}
$$
也可以把前提换成 $\|\sum_iY_i\|_{\rm HS}\ge c$。以上论证同样适用于固定宽度柱体的极限，例如在无限半柱中削弱任意有限范围的键，先作有限柱计算后过极限。假设三维 XY 有中间开温带，则在几乎每个内部温度沿二进柱宽，由[温度预算 (3)](cut.md#无限柱推论)，在这种比较中即使任意选择这些削弱及非负组合，$c/C$ 也必须按严格负幂趋零。事实上可取任意小于 $(p-1)/2$ 的衰减幂。

上述正算子比较仍未建立。注意[单份开迹的首达分解](../erosion/once.md#有限图上的分离)在此重排下给的是 $\mathcal W(S_i v,\Omega)$，两份中只有第一份削弱，一般不能直接用于 (1)。下面给出这个差别的一个检验。

## 只削弱一侧的符号

令半图在 $D$ 内有一条真键，取 $v$ 为全部键删去的单位零荷表。则 $\mathcal W(S_i v,\Omega)$ 在 $e_i\pm q$ 两个指标的主子式为
$$
                      \begin{pmatrix}0&\Omega(q)\\ \Omega(q)&0\end{pmatrix}
$$
其中 $q$ 为该真键的偶极。它有一个负特征值。即使所有键保留，只要对某个 $q$ 有
$$
                      v(q)/v(0)<\Omega(q)/\Omega(0),
$$
同一子式仍有负特征值。这一不等式在两点单键上每次严格削弱时都成立，由 $I_1/I_0$ 的严格递增性，亦即可由单边余弦方差看出。因此要用 (3)，需把两侧的削弱一起估计。

## 任意读数的限制

对固定 $i$，令 $B_i=X D_i X$。有
$$
                       \sum_i\|B_i\|_1^2\le H_D .                    \tag{4}
$$
这里 $\|\cdot\|_1$ 为迹范数。因为 $B_i=X^{1/2}A_i X^{1/2}$，用 Schatten 范数的 Hölder 不等式及 $\|X^{1/2}\|_4=1$ 即得。特别地，在 $D$ 上独立抽 $n\sim u^2,\ m\sim\Omega^2$，则
$$
                   \mathbb E\sum_i
                    |\mathbb E[n_i-m_i\mid n+m]|^2\le H_D .         \tag{5}
$$
为得到平方平均而不只是一阶矩，对任意实有界对角表 $T$，有
$$
       |\operatorname{tr} T B_i|^2
           \le \|A_i\|_{\rm HS}^2\operatorname{tr}(T X T X)
           \le \|A_i\|_{\rm HS}^2\operatorname{tr}(T^2 X^2).
$$
最后一步用 $2T_sT_r\le T_s^2+T_r^2$。代入 $X$，左侧为 $\mathbb E[T(n+m)(n_i-m_i)]$ 的平方，右侧末个迹为 $\mathbb E T(n+m)^2$，优化即可。在任意正算子测量下亦有同样结论。确切说若 $P_j\succeq0$，$\sum_jP_j=I$，则以 $\operatorname{tr}(X P_j X)$ 为结果 $j$ 的概率，$\operatorname{tr}(P_j B_i)/\operatorname{tr}(X P_j X)$ 是相应荷读数。取 $T=\sum_j t_j P_j$，$T^2\preceq\sum_j t_j^2P_j$，由把向量嵌入 $(P_j^{1/2}v)_j$ 的直和即见。于是同样的上界成立。这种读数仍需从下控制。
