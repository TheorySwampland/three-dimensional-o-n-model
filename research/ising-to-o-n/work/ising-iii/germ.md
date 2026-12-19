# 开环带 Markov 分隔的零厚度极限

这里讨论单个三维 Euclidean 磁场的性质。假定它是反射正、共形协变的随机分布，两点测度在光滑紧曲面上无原子，且对每个圆球（含平面极限）有开环带 Markov 分隔。后一条指在内域与外域之间给定任意开分隔环带的全场时，更内和更外的场条件独立。若选用的是整个共形紧化球面上的场，只需先对圆球假定这一性质，其余由换图得出。以下各 $\sigma$ 代数均取完备化。

## 反演在接缝上平凡

以单位球 $B$ 为例，记 $\mathcal F_U=\sigma(\Phi|_U)$，$A_\epsilon=\{1-\epsilon<|x|<1+\epsilon\}$，
$$
\mathcal G=\bigcap_{\epsilon>0}\mathcal F_{A_\epsilon}.
$$
则 $\mathcal G$ 同时含于 $\mathcal F_B$ 及 $\mathcal F_{\overline B^c}$。确实，对 $F\in L^2(\mathcal G)$，归一伸缩 $1-2\epsilon$ 将 $F$ 送入 $L^2(\mathcal F_B)$。在全场概率空间上，伸缩的作用幺正而且强连续，在有界连续柱函数上直接由测试函数拓扑和支配收敛得到，再用稠密性。故 $F$ 属于内域的闭空间。用 $1+2\epsilon$ 同样处理外域。

令 $\Theta$ 是球面反演对实变量的作用。它保留 $\mathcal G$，在 $L^2(\mathcal G)$ 上是幺正对合。反射正性给 $\langle F,\Theta F\rangle\ge0$，故
$$
\Theta F=F\quad (F\in L^2(\mathcal G)).
\tag{1}
$$
若反射正性先给在磁多项式上，由指数矩及稠密性即可推广。平面情形以法向平移取代上述伸缩。此证明不需要先识别 $\mathcal G$ 是否由场在球面上的线性迹生成。

## 正交投影与径向 Hilbert 空间

对严格在球内及球外的有界柱函数 $F,G$ 使用开环带分隔，再送 $\epsilon\downarrow0$。逆向鞅收敛给
$$
E[FG\mid\mathcal G]=E[F\mid\mathcal G]E[G\mid\mathcal G].
$$
按单调类延拓即给两侧全记录的条件独立性。特别地 $\mathcal G=\mathcal F_B\cap\mathcal F_{\overline B^c}$。记 $P$ 是到 $L^2(\mathcal G)$ 的投影，$\Pi_B$ 是到外域记录的投影。对 $F,G\in L^2(\mathcal F_B)$ 有

$$
\boxed{\qquad
\Pi_B F=PF,\qquad
\langle F,\Pi_B G\rangle
=\langle PF,PG\rangle
=E[F\,\Theta G].
\qquad} \tag{2}
$$

末式用 (1) 和 $P\Theta=\Theta P$。特别地，径向正空间的等距映射 $[F]\mapsto PF$ 是满射，因为每个 $\mathcal G$ 变量本身也在内域中。若原来只取磁多项式的闭包，仍用上述稠密性。这是一个可直接用真场条件期望计算的径向空间模型。

假设宽间隙先验比上界为 $L$，例如对 $B(0,1/b)$ 与单位球外的非负读数有 $E[FG]\le L E[F]E[G]$。则归一径向传播 $b^{-D}$ 在此模型中是 Markov 算子，核介于零与 $L$。事实上对边界变量 $H$ 先缩放到半径 $1/b$，再条件化到 $\mathcal G$，由 (2) 正好给 $b^{-D}H$。两个边界副本的联合律由宽间隙比上界控制，所以这一核相对于两份边界律的乘积存在。故 $b^{-D}$ 是 Hilbert–Schmidt 算子，平方范数至多 $L$。若已有强连续自伴径向半群，则由正根泛函演算，所有正时间径向传播均紧。不能据此断言所有正时间均为 Hilbert–Schmidt。

## 球面推进的正损失

在物理半径 $R$ 以内取 $F$。扩大球时 $\Pi_R$ 的像递减，故 $\Pi_R-\Pi_{R'}$ 在 $R'>R$ 时是正交投影。按 (2) 在磁测空间的二次型精确为
$$
\|(\Pi_R-\Pi_{R'})F\|_2^2
=\|[F]_R\|_{\rm rad}^2-\|[F]_{R'}\|_{\rm rad}^2 .
$$
特别地对 $R'=e^t R$，
$$
\|(\Pi_R-\Pi_{e^tR})F\|_2^2
=\langle[F]_R,(1-e^{-2tD})[F]_R\rangle.
\tag{3}
$$
右导数在 $t=0$ 为 $2\|D^{1/2}[F]_R\|^2$，允许无穷大。若 $F$ 支在更内的固定球，这个数有限。

局部变形也有正损失。设 $U$ 为任意小开球，$\Pi_U$ 表示给定其外部。外域代数按包含递减，故
$$
0\le \Pi_B(1-\Pi_U)\Pi_B\le\Pi_B-\Pi_{B\cup U}.
\tag{4}
$$
这里右边只用 $\Pi_{B\cup U}$ 的像含于另外两个像。更明确地，
$\|\Pi_BF\|^2-\|\Pi_U\Pi_BF\|^2\le\|\Pi_BF\|^2-\|\Pi_{B\cup U}F\|^2$。若 $U_1,\ldots,U_m$ 两两正距分离，且具有同时的局部 Markov 分隔，则这些小球的投影互相交换，乘积为 $\Pi_{\cup_i U_i}$。这一点也可由逐球条件期望只在球内重采样、其条件律只依赖本球接缝得出。

(4) 是信息损失的局部比较。它没有把左端识别成量子场论中的局部算子或应力插入。特别地，$\Pi_B$ 是对整个球外的条件期望。把它当作支撑在 $U$ 的算子会漏掉真正的局域化步骤。
