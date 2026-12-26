# 中面振幅的局部似然与正态角得分的平方

取[真实中面](angle.md)的对称固定端 XY 柱与端场 $u,v$，令 $e$ 是实际两端共同方向，$X_i=e\cdot s_i$、$Y_i=e^\perp\cdot s_i$。写
$$
       F=Y_u,\quad G=Y_v,\quad T=\mathbb E FG>0,\quad
       H=T^{-1/2}\mathbb E[F\mid J],\quad
       d_i=Y_i^2,\qquad c_i=\mathbb E(X_i^2-Y_i^2).
$$
$J$ 是真中面。设加权度与场强一致有界。下述有限图估计不要求临界性。研究推导，待复核。

## 只读部分中面振幅

任取 $S\subset J$，记 $\mathcal A_S=\sigma(d_i:i\in S)$，$\mathcal L_\alpha$ 表两端共同转过 $\alpha$ 后的律，观察坐标保持不动。则
$$
 \boxed{\begin{aligned}
     0\le c_i&\le(\mathbb E X_i)^2,\\
   \|\mathcal L_\alpha(d_S)-\mathcal L_0(d_S)\|_{\rm TV}
            &\le C\sin^2\alpha\sum_{i\in S}c_i,\\
   \mathbb E\big|\mathbb E[H^2\mid\mathcal A_S]-1\big|
            &\le \frac C T\sum_{i\in S}c_i .
 \end{aligned}}                                                     \tag{1}
$$
第二行甚至允许 $S$ 取在整柱任何位置。首行由[纵向与横向核之差](commutator.md#二沿外场和横向取轴)。如果读数方向在零角时已与端方向相差 $\varphi$，第二行的系数改为 $|\sin^2(\varphi+\alpha)-\sin^2\varphi|$。

**证明。** 先沿 $0\le\alpha\le\pi/2$ 转动。给定全部 $d$，第一色符号、第二色符号的场分别为
$\sqrt{1-d_i}\,(u_i+v_i)\cos\alpha$ 和 $\sqrt{d_i}\,(u_i+v_i)\sin\alpha$。振幅律满足 FKG 格条件，且随 $\alpha$ 增加，后一个密度对前一个密度的比沿各 $d_i$ 递增。确实对数密度的 $\alpha$ 导数为
$$
 \sum_i(u_i+v_i)\left[
      \cos\alpha\,\mathbb E_\alpha[Y_i\mid d]
                -\sin\alpha\,\mathbb E_\alpha[X_i\mid d]\right].
$$
第二色均值随各振幅递增，第一色随各振幅递减，见[两色正场比较](../winding/component.md#有限图不等式)。因此可把[单调回归式 (3)](../amplitude/patch.md#两个振幅向量)用于完整振幅的密度比和揭示集 $S$。单点条件分布相对反正弦律有统一双边界，故对 $0\le\alpha_0\le\alpha_1\le\pi/2$，
$$
 \|\mathcal L_{\alpha_1}(d_S)-\mathcal L_{\alpha_0}(d_S)\|_{\rm TV}
             \le C\sum_{i\in S}(\mathbb E_{\alpha_1}d_i-
                                             \mathbb E_{\alpha_0}d_i).
$$
由共同旋转，右端恰等于
$C(\sin^2\alpha_1-\sin^2\alpha_0)\sum_{i\in S} c_i$。两个轴反射都不改变振幅，故可把任意角折回第一象限。

第三行还可不用角微分极限。给定真中面两侧独立，镜像给 $\mathbb E[FG\mid J]=T H^2$，因而
$$
       \mathbb E[H^2\mid\mathcal A_S]
          =\frac1T\mathbb E[K_d(u,v)\mid\mathcal A_S],
       \qquad K_d(u,v)=\mathbb E[Y_uY_v\mid d].                     \tag{2}
$$
这里 $d$ 取整柱。$K_d(u,v)$ 是 $d$ 的递增非负函数，由横向无场 Ising 的正关联不等式。再用一次单调回归，(1) 第三行的左边至多
$$
            \frac C T\sum_{i\in S}\operatorname{Cov}(FG,d_i).
$$
每项非负，且由[横向四点正关联](../amplitude/ward.md#一个逐窗估计)和二次转角，
$$
 \begin{aligned}
   2\operatorname{Cov}(FG,d_i)
      &\le\operatorname{Cov}((F+G)^2,d_i)
        \le\operatorname{Cov}((F+G)^2-X_{u+v},d_i)\\
      &=\left.\partial_\alpha^2\mathbb E_\alpha d_i
                            \right|_{\alpha=0}=2c_i .
 \end{aligned}                                                       \tag{3}
$$
第二个不等式用纵向均值与振幅反向单调。还得到一个等价描述。式 (2) 右侧正是按 $FG$ 插入改权后振幅边缘的密度，亦为按[两端贯穿簇](../amplitude/ward.md#三层非负分解)改权后的密度。

## 任意局部角与整条正态似然

现在令 $T\to\infty$。允许在每张中面选择一条统一轴，记轴的偏转为 $\varphi$，$S$ 上取相对于该轴的振幅资料 $\mathcal A_{S,\varphi}$。若
$$
           \left(\frac{|\sin 2\varphi|}{\sqrt T}+\frac1T\right)
                              \sum_{i\in S} c_i\longrightarrow0,     \tag{4}
$$
则对每个有限阶 $k$ 及 $C^k_{\rm loc}(\mathbb R)$ 上任一有界连续泛函 $\Psi$，
$$
 \mathbb E\left|
      \mathbb E[\Psi(Q_T)\mid\mathcal A_{S,\varphi}]
           -\mathbb E[\Psi(h\mapsto e^{hZ-h^2})]\right|\to0,
          \qquad Z\sim N(0,1).                                      \tag{5}
$$
$Q_T(h)$ 是中面密度平方根在共同转角 $h/\sqrt T$ 下的比。确实对每个固定实数 $h$，(1)、(4) 给
$$
       \mathbb E\left|\mathbb E[Q_T(h)^2\mid\mathcal A_{S,\varphi}]-1
                                                       \right|\to0 .
$$
其余完全用[中面似然的高斯极限](orbit.md#三高斯报告不能检出这一模式)的指数矩唯一性证明即可。特别地，$H$ 及其一切有界连续函数对这些资料均不可检出。在[无界纪录](visible.md#单侧真记录的角信息)下，$H$ 的次高斯界还允许任意固定多项式增长的连续函数，外层绝对值可换成任意固定正次幂。

三维 $\beta_\chi$、非零全格距磁极限及无界曲率纪录下，取[一臂指数](../charge/soft.md) $\delta>0$。若 $|\sin 2\varphi|\le C/\sqrt T$，则 (4) 只需
$$
                    |S|a_R^2=o(T^\delta).
$$
由 $2\Delta>1$，中面上的任意 $O(R)$ 点表均可，甚至允许 $O(R^{1+\eta})$ 点，其中 $0<\eta<2\Delta-1$。这同时给出 (2) 的贯穿改权在该点表上的总变差趋零。对一般角度，充分条件改为 $|S|a_R^2=o(T^{\delta-1/2})$。这些结论尚未覆盖整张中面，单点影响的一范数在整面上可能过大。
