# 保留球面铁磁图的边观测

令原图自旋 $s_i\in S^{N-1}$，无向边 $e=ij$ 耦合 $J_e\ge0$，轴场项为 $h_iX_i$，其中 $h_i\ge0$。记 $T_e=s_i\cdot s_j$。下面的观测在所有 $N$ 中都有同一构造。严格纵横差和三点核的应用取 $N\ge4$。

## 隐去高斯中点的方向

在任意选定的正强度边上取 $0<\eta_e\le J_e$。给定自旋，独立取标准 $N$ 维高斯 $\gamma_e$，只记录
$$
 R_e=|\sqrt{\eta_e}(s_i+s_j)+\gamma_e|.
$$
**后验图。** 保留所有原顶点和轴场。每条观测边降至强度 $J_e-\eta_e$，再插入一个新的独立球面先验点 $v_e$，用两条强度都是 $\sqrt{\eta_e}R_e$ 的边将它接到 $i,j$。给定全部记录，原自旋的条件律恰是这个普通铁磁图在原顶点的边缘。

确实，高斯向量取极坐标 $r v$ 后，密度除去只含 $r$ 的因子为
$$
 \exp\big(\sqrt{\eta_e}r\,v\cdot(s_i+s_j)-\eta_e(1+T_e)\big).
$$
乘回原作用并对各点的 $v$ 作均匀球面积分即得。也可把场 $h_iX_i$ 视为到固定自旋 $e_X$ 的边，观测后的剩余轴场和新点轴场都非负。在原边上作多次独立观测时只须各次 $\eta$ 之和不超过 $J_e$。若后一步的边和强度仅由已有记录与外加独立随机数决定，逐步使用同一条件密度公式仍有效。

记 $\mathcal R$ 为观测记录，包含外加的抽样随机数。加上角标 $\omega$ 表示该后验中的矩及协方差。对任意有限支撑实向量 $b$，仍有
$$
 \begin{aligned}
 H^\omega_{ij}&\le
 \min\{\theta_{N-1}(m_i^\omega),\theta_{N-1}(m_j^\omega)\}\,G^\omega_{ij},
 \qquad |H^\omega_{ij}|\le G^\omega_{ij},\\
 Q_i^\omega(b)&=-\operatorname{Cov}(Y_iY_b,X_b\mid\mathcal R)\ge0,
 \qquad
 2m_i^\omega Q_i^\omega(b)\ge
        (G^\omega_{ib}-H^\omega_{ib})^2 .
 \end{aligned}                                                     \tag{1}
$$
这是直接在增广图中应用[严格纵横差](gap.md)及[三点半正定核](response.md)。定义 $Y_b=\sum b_jY_j$，对 $X_b$ 同样约定。增广图的测试向量在新点取零。任意给定的记录均保留横向正交对称，故
$$
 \mathbb E G^\omega_{ij}=G_{ij},\qquad
 \mathbb E H^\omega_{ij}=H_{ij}
     -\operatorname{Cov}(m_i^\omega,m_j^\omega).                    \tag{2}
$$
这些结论对非负同轴场的有限图局部极限也成立。对固定有限个记录，给定半径的密度因子在原自旋上是严格正的局部连续函数，故可直接取局部极限。对固定的可数观测族，再取增大的有限子族并用条件期望的鞅收敛定理，得到 (1) 和 (2) 几乎处处成立。对 $b$ 先用可数有理向量，再用连续性。

## 有限个既有边的多项式

对观测边和任意整数 $k\ge0$，有一个显式多项式 $P_{k,\eta_e}$ 满足
$$
 \mathbb E(P_{k,\eta_e}(R_e^2)\mid s)=(1+T_e)^k .
$$
在 $t=0$ 取系数即可定义该多项式。
$$
 P_{k,\eta}(x)=
 \frac{k!}{\eta^k}\,[t^k]\,(1+t)^{-N/2}
     \exp\!\left(\frac{t x}{2(1+t)}\right).
$$
确实，高斯平方配方给
$$
 \mathbb E\left[
  (1+t)^{-N/2}\exp\left(\frac{t|\gamma+\mu|^2}{2(1+t)}\right)
 \right]=\exp(t|\mu|^2/2).
$$
在零点的一个邻域内可在期望中取任意阶导数。代入 $\mu=\sqrt\eta(s_i+s_j)$ 即证。特别 $T_e$ 的估计量是 $(R_e^2-N)/(2\eta_e)-1$。

把任一有限组既有正强度边的多项式 $F=F((T_e)_{e\in D})$ 用 $\prod_{e\in D}(1+T_e)^{k_e}$ 展开。逐因子代入上式，得到局部读数 $\widehat F$，条件于自旋有
$$
 \mathbb E(\widehat F\mid s)=F,\qquad
 \sup_s \mathbb E(|\widehat F|^p\mid s)<\infty
 \quad(1\le p<\infty).
$$
这里只用到不同边的噪声条件独立和高斯平移量一致有界。构造不要求指定边彼此不相交。若原图没有 $uv$ 边，本段没有直接给出非邻接点积 $s_u\cdot s_v$ 的估计量。

## 长波重构和稀疏抽样

在三维最近邻图上，取固定有限边模板 $D$ 的平移 $x+D$，记相同多项式的平移为 $F_x$。每条边取同一固定的 $\eta\in(0,\beta]$。给定自旋，$\widehat F_x-F_x$ 均值为零，模板不共边时相互独立，故对任意有限支撑实系数 $a_x$ 有
$$
 \mathbb E\operatorname{Var}\left(\sum_x a_x F_x\mid\mathcal R\right)
 \le \mathbb E\left|\sum_x a_x(F_x-\widehat F_x)\right|^2
 \le C_{F,\eta}\sum_x a_x^2 .                                      \tag{3}
$$
第一步由条件期望的最小二乘性质，第二步由有限重叠数和二阶矩界。有限个模板可一并使用。

也可对模板中心独立地以概率 $p$ 标记，只对被标记模板的边并集作一次观测。标记与原自旋和噪声独立。把估计量换成 $\mathbf1_{\{x\text{ 标记}\}}\widehat F_x/p$，同一证明把 (3) 的常数放大为 $C_{F,\eta}/p$。可以预先抽出所有高斯变量，计算估计量时只读取标记中心所需的半径。不同模板若共用边，则使用同一个半径，不累加其 $\eta$。

特别在 $a_x=L^{-5/2}f(x/L)$、$f$ 有界且紧支的情形，条件方差的期望为 $O(1/(pL^2))$。因此即使 $p\downarrow0$，只要 $pL^2\to\infty$，全部这些边多项式的长波和也在均方意义下由观测重构。对任何有限组依赖原自旋的平方可积读数，稀疏标记还使相应后验均值趋于其原均值，前提是原态尾平凡。具体地，先排除任一固定大盒附近有标记模板的事件，其概率随 $p$ 趋零。其余观测仅用盒外自旋及独立噪声，条件期望的二阶投影至多为给定整个盒外自旋的二阶投影。再增大盒子并用反向鞅定理即可，非有界读数先截断。这个固定局部结论没有给出对扩大测试窗的一致逐点误差率。

## 三点响应的精确分解

取 $X_b^\omega=\mathbb E(X_b\mid\mathcal R)$，$G^\omega_{ib}=\mathbb E(Y_iY_b\mid\mathcal R)$。由全协方差公式和 (1)，
$$
 Q_i(b)+\operatorname{Cov}(G^\omega_{ib},X_b^\omega)
 =\mathbb E Q_i^\omega(b)\ge0,
 \quad
 2m_i\mathbb E Q_i^\omega(b)\ge
 \left(G_{ib}-H_{ib}+\operatorname{Cov}(m_i^\omega,X_b^\omega)\right)^2.
                                                                    \tag{4}
$$
末式用 Cauchy–Schwarz 及 $\mathbb E m_i^\omega=m_i$。对于任何 $\mathcal R$ 可测估计量 $V$，还有
$$
 |\mathbb E Q_i^\omega(b)|
 \le \|Y_iY_b-G_{ib}\|_2\,
       \|X_b-V\|_2 .
$$
从 (3) 到这个三点余项很小仍需额外的重构或正交估计。特别是把 $X_b$ 用两个远点的点积或盒磁化平方替换时，必须同时控制替换误差和 $Y_iY_b$ 的范数。
