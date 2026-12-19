# 自由盒精确中心的单点纵场判据

考虑三维最近邻铁磁球面模型，$N\ge4$，$\beta>0$。假设最大平移不变态磁化 $m_*=0$，记唯一平移不变 Gibbs 态为 $\pi$。取普通零场自由立方体 $Q_L=[-L,L]^3$，令 $\mu_{L,h}$ 表示在全盒加同一纵场 $hX$ 后的律。取 $Y$ 为正交方向，
$$
 m_L(h)=\mu_{L,h}(X_0),\qquad
 k_L(h)=\sum_{j\in Q_L}\mu_{L,h}(Y_0Y_j).
$$
下面的充分条件只涉及真正自由盒精确中心的磁化，不用移动根、改变长宽比或处理复数转移幂。

## 结论

存在常数 $c_\beta<\infty$，取
$a_L=c_\beta\log L/L$。对任意趋于无穷的边长序列，
$$
 \boxed{\quad
 I_L=\int_0^{a_L}m_L(h)\,\frac{dh}h\ \longrightarrow0
 \quad\Longrightarrow\quad
 \mu_{L,0}\ \xrightarrow{\rm loc}\ \pi .
 \quad}                                                              \tag{1}
$$
全局旋转给 $m_L(h)=h k_L(h)$，且 $k_L$ 在 $h\ge0$ 上不增。这一单调性是[三点半正定核 (1)](response.md)取 $i=0$、$b=\mathbf1$。故有等价的离散条件
$$
 I_L\to0\quad\Longleftrightarrow\quad
 \sum_{j=0}^{\lceil 3\log_2 L\rceil}m_L(2^{-j}a_L)\to0.                \tag{2}
$$
确实，每个 $[u/2,u]$ 的积分在 $m_L(u)/2$ 和 $m_L(u/2)$ 之间，余下的尾用 $k_L(h)\le|Q_L|$，总计 $O_\beta((\log L)/L)$。特别地，在这段场区间上 $\sup m_L(h)=o(1/\log L)$ 足够。若存在不同于 $\pi$ 的局部极限，在产生该极限的序列上 $I_L$ 的下极限严格正，且至少有一个 (2) 中的尺度达到 $c/\log L$。仅知固定正场极限磁化随场趋零尚不能验证 (1)。

## 有限点间的比较

对每一固定点 $i$，存在常数 $C_i$，使
$$
 m_{L,i}(h)=\mu_{L,h}(X_i)\le C_i m_L(h)
 \qquad(0<h\le1)
                                                                    \tag{3}
$$
对包含从 $0$ 到 $i$ 的固定路径的全部盒成立。给定 $r_x=|X_x|$ 和其余方向后，$X$ 符号服从耦合 $\beta r_xr_y$、场 $h r_x$ 的 Ising 模型，其正场均值 $b_i(r)$ 随每个 $r_x$ 不减。对连接两点的固定简单路径 $\gamma$，由 Griffiths 不等式逐边有
$$
 b_0(r)\ge b_i(r)\prod_{xy\in\gamma}\tanh(\beta r_xr_y).
$$
事实上把外场接共同鬼点，$b_x=\langle\sigma_x\sigma_g\rangle\ge
\langle\sigma_x\sigma_y\rangle b_y$，再用二点对增边的单调性。

给定路径外自旋，路径内的条件律与球面先验乘积之比有正的共同上下界，常数只看路径、$\beta$ 和场上界。进而给定路径外半径，路径内的半径也与相应乘积先验一致可比。令 $E$ 为路径上全部 $r_x\ge 1/2$ 的事件，按乘积先验的正关联，先验下 $r_i b_i(r)$ 与 $\mathbf1_E$ 正关联。通过密度比得到
$\mathbb E[r_i b_i(r)\mathbf1_E]\ge c_\gamma\mathbb E[r_i b_i(r)]$。将前述路径下界在 $E$ 上使用，得 (3)。

## 局部试验和场的积分

固定有限窗 $D$，考虑局部附加权重
$$
 e^{V+t\cdot X},\qquad
 V=\sum_{a<b\in D}v_{ab}s_a\cdot s_b,\qquad
 v_{ab}\ge0,\quad t_i\ge0\ (i\in D).
$$
以 $\langle\cdot\rangle_{h,V,t}$ 表示相应倾斜，在 $D$ 外令 $t_i=0$。任取固定 $i$。场求导和[余维二的协方差支配](../../ising-ii/lorentz.md)给
$$
 \left|\frac d{dh}\langle X_i\rangle_{h,V,t}\right|
 \le\sum_j\langle Y_iY_j\rangle_{h,V,t}
 \le C_{i,D,V,t,\beta,N}\, k_L(h).                                   \tag{4}
$$
说明第二步。给定全部 $Y$ 以外坐标，$Y$ 的符号是零场 Ising。加上 $t$ 只改变环境边缘，密度比有界。每条新边 $ab$ 再给出符号因子
$1+w_{ab}\sigma_a\sigma_b$ 乘有界正数，$0\le w_{ab}\le1$。所有环境边缘与未加权的原环境边缘仍有常数上下界。固定环境，分母去掉正因子后至少为一。对分子按新边子集展开，用 Ising 单伙伴不等式
$$
 \left\langle \sigma_j\prod_{x\in S}\sigma_x\right\rangle
 \le\sum_{x\in S}\langle\sigma_j\sigma_x\rangle
$$
于约去重数后的 $S\subseteq \{i\}\cup D$，包括 $j\in S$ 的情形。该不等式由[电流的单伙伴界](../../continuity/face.md#平面自旋和剩余符号)及其余矩至多一得到。若伙伴 $x=i$，乘回 $|Y_iY_j|$ 即可；若 $x\ne i$，它必为已选新边的端点，该边的 $w_{ab}\le v_{ab}|Y_aY_b|$ 给回所需的 $|Y_x|$。故平均后
$$
 \langle Y_iY_j\rangle_{h,V,t}
 \le C\sum_{x\in\{i\}\cup D}\mu_{L,h}(Y_xY_j).
$$
对 $j$ 求和，用原模型的 Ward 行和及 (3) 即得 (4)。因而从 $0$ 到 $a_L$ 加场改变每个固定试验的纵向均值至多 $C I_L$。

## 从纵向试验恢复局部律

取 $D_0=12\beta+1$，例如可用 $c_\beta=1000D_0$。按[加权旋转和壳层去边](../../ising-ii/positive.md#居中局部极限)比较 $\mu_{L,a_L}$ 与同场无限体积平移不变态的局部读数。具体取壳半径 $R=\lfloor L/2\rfloor$，
$\lambda=\log(1+a_L/(2D_0))\ge a_L/(4D_0)$，锁定场 $M=e^{\lambda R/4}$。每个固定局部试验下两次去边的误差至多
$$
 C\left[(M+C) R a_L^{-1/2}
              e^{-\lambda(R-C)/2}+R^2 M^{-1/2}\right]\longrightarrow0 .
$$
因此 $a_L$ 场的局部极限为 $\pi$，使用了同场无限体积态在零场的平移不变聚点唯一。所有固定局部有界连续正权倾斜也随之收敛。

现令 $\eta$ 为零场自由盒的任意局部聚点。由 (4) 和 $I_L\to0$，$\eta$ 和 $\pi$ 在每个 $V,t$ 的倾斜中有相同的 $X_i$ 均值。沿 $t$ 积分知它们在仅加 $V$ 后的 $X_D$ 分布相同。原律也有相同的 $X_D$ 分布。令 $E_\epsilon$ 表示 $D$ 中全部 $X_i>1-\epsilon$，该事件由有限能量具有正概率。于是
$$
 \frac{\eta(e^V\mathbf1_{E_\epsilon})}{\eta(e^V)\eta(E_\epsilon)}
 \ \longrightarrow\ \frac{e^{\sum v_{ab}}}{\eta(e^V)} ,
$$
对 $\pi$ 也同样。两个比值在每个 $\epsilon$ 相同，故 $\eta(e^V)=\pi(e^V)$。非负参数的 Laplace 变换确定局部 Gram 矩阵律。两态内部正交不变，完成 (1)。

## 单点条件的一种等价替换

同一张原图上记 $m_{L,i}(h)=\mu_{L,h}(X_i)$。若只关心 (1) 的积分是否趋零，则可把 $m_L(h)$ 换成任何固定非空窗的非负加权平均，权重总和一。两个方向的比较都由 (3) 交换路径端点得到，常数对整个弱场区间一致。这项替换不允许把窗口随 $L$ 增大而忽略路径常数。
