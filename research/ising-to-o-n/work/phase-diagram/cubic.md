# Q1　只用最近邻差的三次谐波

$D$ 是周期立方体的最近邻差，每条无向边选一次方向，$(Ds)_{ab}=s_a-s_b$。本页目标是让不同温度使用完全相同的观测函数，并能把温度比较写在共同的单位球面上。$V=L^3$，$L\ge4$ 为偶数，$M$ 为全盒均值。

## 一　代数恒等式

对边向量表 $y$ 写
$$
 w(y)=(D^{\mathsf T}D)^+D^{\mathsf T}y,\qquad
 h_{ab}(y)=(w_a(y)+w_b(y))/2,\qquad
 \Psi(y)=-\frac1V\sum_{e=ab}y_ey_e^{\mathsf T}h_e(y).
$$
上标 $+$ 为在常数正交补上取逆、常数空间置零。此向量三次齐次多项式与逆温无关。对单位自旋有
$$
 \boxed{\qquad
  \Psi(Ds)=A(s)M,\qquad
  A(s)=\frac1V\sum_{e=ab}(s_a-s_b)(s_a-s_b)^{\mathsf T}.
       \qquad}                                                       \tag{1}
$$
因为 $w_a(Ds)=s_a-M$，每个差向量与端点和正交。虽无一阶均值信息，差表仍能通过三阶量恢复均值乘一个正矩阵。

每个分量都是边表欧氏空间上的谐函数。设 $g$ 为标准独立边高斯，$G=(D^{\mathsf T}D)^+$。$w(g)$ 的协方差为 $G\otimes I_N$，$g_{ab}$ 和 $h_{ab}(g)$ 的协方差为 $(G_{aa}-G_{ab}+G_{ba}-G_{bb})I_N/2=0$。二者独立。而 $\sum_e h_e(y)=3\sum_i w_i(y)=0$。故把 $y$ 换成 $y+\sqrt u\,g$ 后取期望，二阶收缩全部消去，得到 $\Psi(y)$。这也直接证明其 Laplace 算子为零。

## 二　带噪时的统一估计

取
$$
   y=tDs+\sqrt t\,g,\qquad 0<t\le1 .
$$
对每个确定的单位自旋表，
$$
 \mathbb E_g[t^{-3}\Psi(y)]=A(s)M,\qquad
 \mathbb E_g|t^{-3}\Psi(y)-A(s)M|^2
     \le C_N\left(\frac1{Lt}+\frac1{Vt^2}+\frac1{Vt^3}\right).        \tag{2}
$$
因而 $Lt\to\infty$ 即可恢复，乃至允许 $t$ 趋零。

为证二阶界，记 $d_e=(Ds)_e$，$b_e=h_e(Ds)$，$\xi_e=h_e(g)$。$|d_e|,|b_e|\le2$。在线性映射 $g\mapsto(\xi_e)_e$ 中，每行平方和有界，算子范数至多 $CL$。确实三维周期格林核的对角
$$
  G_{aa}=V^{-1}\sum_{k\ne0}(4\sum_i\sin^2(\pi k_i/L))^{-1}
       \le C L^{-1}\sum_{0<|k|\le 2L}|k|^{-2}\le C
$$
（取居中频率），而 $G$ 的算子范数至多 $CL^2$。端点均值映射范数有界。

按 $t^{-1/2}$ 的次数展开 $\Psi(d+t^{-1/2}g)$，略去负号和 $1/V$，三阶以内的随机项依次为
$$
 \begin{aligned}
 &\sum_e\{(d_eg_e^{\mathsf T}+g_ed_e^{\mathsf T})b_e
                                +d_ed_e^{\mathsf T}\xi_e\},\\
 &\sum_e\{(g_eg_e^{\mathsf T}-I)b_e+
                       (d_eg_e^{\mathsf T}+g_ed_e^{\mathsf T})\xi_e\},\\
 &\sum_e(g_eg_e^{\mathsf T}-I)\xi_e .
 \end{aligned}
$$
第一行的二阶矩由算子范数至多 $C_N VL^2$。第二行是中心二次型，系数矩阵平方和至多 $C_NV$，因为一个指标固定了 $e$，剩余系数只用有界行平方和。第三行是纯三阶 Wick 多项式，因为同边 $g_e$ 与 $\xi_e$ 无收缩。系数张量的平方和也至多 $C_NV$，此时前两个指标均来自同一条边。对称化不增范数，由高斯配对后二者的二阶矩至多为相应平方和的 $2!,3!$ 倍。除回 $V^2$ 得 (2)。

## 三　同一多项式检测有序

若 $s$ 服从零场周期律，逆温 $\beta$ 属于正紧区间，则对某个 $c>0$ 一致有
$$
                     \Pr(A(s)\not\succeq c I)\le C e^{-c V}.
$$
确实从一条轴向取 $V/2$ 条顶点不交的边。对任意固定单位向量 $u$，给定一条边两端之外全部自旋，$(u\cdot(s_a-s_b))^2\ge1$ 的条件概率有一致正下界，由局部有限能量即可。对负指数矩逐对条件化再用 Chernoff，可得 $u^{\mathsf T}Au$ 下尾。因 $\|A\|\le12$，固定精度有限网给所述矩阵界。

因此对任意 $\beta_L\to\beta$，$Lt\to\infty$，用[全盒磁化的球面极限](loop.md)及 (1)–(2) 即知
$$
 \liminf_L\mathbb E |t^{-3}\Psi(y)|^2\ \ge c^2m_*(\beta)^2,
 \qquad
 \limsup_L\mathbb E |t^{-3}\Psi(y)|^2\ \le144m_*(\beta)^2 .            \tag{3}
$$
若 $m_*>0$，则 $|t^{-3}\Psi(y)|\ge c m_*/2$ 的概率趋一。若 $m_*=0$，该向量在均方下趋零。反之，一次多项式探测均值方向时，由平移不变性 $\mathbb E[(Ds)_eM^{\mathsf T}]=0$，二次多项式由反号对称也与 $M$ 正交。因此这里三次是能与 $M$ 有非零内积的最低次数。

更精确地，令 $u_\beta$ 为无限体积近邻点积均值，$a,b$ 如[严格质量界](strict.md)，置
$$
           p_\beta=\frac6N\{1-u_\beta-(N-1)(b-a)\}.
$$
由[全盒方向与局部二次观测的联合极限](split.md#三实际长度)，在有序点 $A(s)$ 沿 $M$ 的特征值趋于 $p_\beta$。具体地，将上文 (1) 的矩阵写成六倍同址矩阵减六倍近邻对称矩阵的平均，逐轴用联合极限再极化即可。故
$$
               |t^{-3}\Psi(y)|^2\longrightarrow p_\beta^2 m_*(\beta)^2
                       \quad\text{于 } L^1.                         \tag{4}
$$
在无磁化点直接由 (3) 得到同式，取 $a=b=0$。有序点必有 $p_\beta\ge c$。

## 四　换成同一球面上的角积分

固定公共的 $b_0$，令 $\beta=b_0-t>0$。由 $\|Ds\|^2=6V-2U(s)$ 配方，给定 $y$ 后自旋的逆温是 $b_0$，外场为 $D^{\mathsf T}y$，总和严格为零。记录边缘为
$$
 d\eta_t(y)=c_t\exp(-|y|^2/(2t))Z_{b_0}(D^{\mathsf T}y)\,dy ,
$$
其中 $Z_{b_0}(h)$ 是带场的自旋配分函数，$c_t$ 负责归一化。公式对任意固定 $t>0$ 成立，(2) 对固定 $t>1$ 也由原证明直接成立。

令 $r=|y|/\sqrt V$，则 $r^2$ 依概率趋于
$$
          \rho(t)^2=3Nt+6t^2(1-u_{b_0-t}).
$$
这是高斯大数律及零场能量集中，后者由[球面分类](../continuity/sphere.md)和能量为旋转不变量得到。$\rho$ 严格递增，因为 $u_\beta$ 由压强凸性随 $\beta$ 不减。在边表空间的单位球面上定义
$$
 F_L(r)=
 \frac{\int|\Psi(\sqrt V\,\omega)|^2
       Z_{b_0}(r\sqrt V D^{\mathsf T}\omega)\,d\sigma(\omega)}
      {\int Z_{b_0}(r\sqrt V D^{\mathsf T}\omega)\,d\sigma(\omega)} .
$$
积分的可观测量是固定三次谐波的模平方。由齐次性，给定 $r$ 后 (4) 左边的条件均值为 $(r/t)^6F_L(r)$。因此对 $\eta_t$ 的半径边缘而言，
$$
       F_L(r)\ \longrightarrow\
       (t/\rho(t))^6 p_\beta^2 m_*(\beta)^2
                        \quad\text{依概率}.                          \tag{5}
$$
用的是 (4) 的 $L^1$ 收敛及条件期望收缩。这里没有把典型半径替换成精确的极限半径。

若 $\alpha<\theta<b_0$ 发生重入，则存在确定的 $r_-<r_+$（随 $L$ 而变），分别趋于 $\rho(b_0-\theta),\rho(b_0-\alpha)$，使 $F_L(r_-)\to0$，而 $F_L(r_+)$ 有严格正极限。更强地，在两个相应半径律下可各选概率趋一的集合，在整个集合上一致满足所述收敛。这由 (5) 取缓慢缩小的容差得到。因而只需在这两组半径之间控制同一角积分的相对增幅。尚未证明的一步是排除 $Z_{b_0}$ 的角权在增大半径时把该三次谐波从零极限放大到正极限。谐性本身不控制倾斜后的角分布。
