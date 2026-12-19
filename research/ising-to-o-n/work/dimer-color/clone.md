# 高编号克隆与双副本平方

这里给出[匹配表示](../sector/matching.md)和[正交多项式表示](diagram/fock.md)的一项补充。在支持平方泡图的窗口上，可用每点一个指定克隆的同点二阶导数逼近两个副本的低频乘积。这个同点算子在两组正交坐标上有完全相同的作用。逼近只要求二点输入，不预设四点亏损或高斯性。

## 有限图的匹配读数

在有限物理点集上取实对称逐项非负矩阵 $T$，行和至多 $b$。单位圆自旋用密度
$$
\exp\left(\sum_{x,y} T_{xy} z_x\bar z_y\right),
\qquad G_{xy}=\langle z_x\bar z_y\rangle .
$$
对角只给常数。令 $c_k=4/j_{0,k}^2$，克隆二分图的边权是
$$
W_{xi,yj}=\delta_{xy}\delta_{ij}c_i^{-1}+T_{xy}.
$$
以下读数总先取克隆截断数 $L\to\infty$ 的极限，再改变指定的克隆编号 $k$。用 $g_{u,v}$ 表示一对指定正负克隆洞的匹配配分比。若下标是物理点则对该点所有克隆求和，故 $g_{x,y}=G_{xy}$。写 $x_k$ 表示指定第 $k$ 个克隆，
$$
B=I+TG,\qquad C=T+TGT.
$$

**命题一。** 有仅依赖 $b$ 的常数 $C_b$，使
$$
\begin{aligned}
0&\le B_{xa}-c_k^{-1} g_{a,x_k}\le C_b c_k B_{xa},\\
0&\le C_{xy}-c_k^{-2} g_{x_k,y_k}\le C_b c_k C_{xy} &&(x\ne y),\\
0&\le g_{x_k,x_k}\le c_k .
\end{aligned}                                                        \tag{1}
$$
第二式不能用于对角线。

**证明。** 逐项展开所有 $T$ 边，包括自环。记 $n_{uv}$ 为插入 $z_u\bar z_v$ 的次数，$m_x$ 是在 $x$ 的正腿数，含外腿与自环，也等于负腿数。局部选中 $m$ 个克隆，集合权重为 $\prod_{i\in S}c_i$，两种符号的 $m$ 条腿分别独立均匀双射到此集合。[Bessel 乘积](../sector/matching.md)给初等对称式 $e_m(c)=1/(m!)^2$。一条指定负腿落在克隆 $k$ 的比例 $p_k(m)$ 满足
$$
0\le m-\frac{p_k(m)}{c_k}
 =m\left(1-\frac{e_{m-1}(c_{\ne k})}{e_{m-1}(c)}\right)
\le c_k m(m-1)^2.
$$
最后一步用 $e_{m-1}(c)-e_{m-1}(c_{\ne k})=c_k e_{m-2}(c_{\ne k})$，$e_{-1}=0$。两条异号腿在同一物理点同时落在 $k$ 的比例为 $p_k(m)/m\le c_k$，即给出第三式。所有克隆极限都可用原展开上有界的选择比例作支配，或者先对非负分子分母分别应用单调收敛。

把带外腿 $z_a\bar z_x$ 的边展开除以真空配分函数，所得正测度记作 $\mu_{ax}$，其质量为 $G_{ax}$。由于 $m_x=1_{a=x}+\sum_u n_{xu}$，删一个选中的箭头后端点 $x$ 消去，故
$$
\int m_x\,d\mu_{ax}=\delta_{ax}+\sum_u T_{xu}G_{au}=B_{xa}.
$$
对 $d_x=\sum_u n_{xu}$ 和下降阶乘 $(d)_r$，同样删去 $r$ 个不同箭头，得到
$$
\int (d_x)_r\,d\mu_{ax}
 =\sum_{u_1,\ldots,u_r} \prod_i T_{xu_i}
   \left\langle z_a z_x^{r-1}\prod_i\bar z_{u_i}\right\rangle
 \le r! b^{r-1}\sum_u T_{xu} G_{au}\qquad(r\ge1).
$$
这里用[复 Wick 上界](../loop/overlap.md)，与 $a$ 配的那一腿保留 $G_{au}$，其余因子至多一。因此 $\int m_x^3\,d\mu_{ax}\le C_b B_{xa}$，给出第一式。

对 $x\ne y$ 及外腿 $z_x\bar z_y$，用 $m_x=\sum_u n_{ux}$、$m_y=\sum_v n_{yv}$。从两组中各删一条箭头，对应的带权和是
$$
\int m_x m_y\,d\mu_{xy}
 =\sum_{u,v}T_{ux}G_{uv}T_{yv}+T_{yx}=C_{xy}.
$$
末项是两次选中同一条 $y\to x$ 箭头的贡献。更一般地，对 $1\le p,q\le3$，有
$$
\int (m_x)_p(m_y)_q\,d\mu_{xy}\le C_b C_{xy}.
$$
确实，若两组所选箭头有重合，任一重合项都含 $T_{yx}$，其余因素用行和与自旋矩模至多一控制。若无重合，移除选中的箭头后留下 $p$ 条 $u_i$ 正腿和 $q-1$ 条 $y$ 正腿，负腿是 $q$ 条 $v_j$ 和 $p-1$ 条 $x$。在每个 Wick 配对中至少有一条 $u_i$ 与一条 $v_j$ 相配，给出 $(TGT)_{xy}$ 因子，其余因子仍只付固定常数。不同物理点的克隆选择独立。用上面对 $p_k(m)$ 的估计，误差由 $c_k\int(m_x^3m_y+m_xm_y^3)\,d\mu_{xy}$ 控制。这证明 (1)。

## 冗余算子的范数逼近

再假定 $W$ 有[非负 Gram 分解](diagram/fock.md)，例如 $T$ 非负且对角占优，或在这类矩阵上再加非负向量的外积。沿用该页的 $P,\Psi,Z,d_i$，令 $d_x=\sum_k d_{x,k}$ 表示物理点导数。对非负对角矩阵 $h$ 与实对称矩阵 $H$ 记
$$
D_{h,k}=\sum_x h_x c_k^{-2} d_{x,k;X}^2P
       =\sum_x h_x c_k^{-2} d_{x,k;Y}^2P,\qquad
M_H=Z^{-1}\sum_{x,y} H_{xy} (d_x\Psi)\otimes(d_y\Psi).
$$
张量积式先在原来两份独立副本的坐标中写，再用同一个酉变换移回 $X,Y$。以下内积按 $L\to\infty$ 的极限理解，涉及的范数都由有限多个匹配读数给出。

**命题二。** 统一有
$$
\boxed{\displaystyle
\|D_{h,k}-M_{ThT}\|^2
\le C'_b c_k \|h^{1/2} TGT h^{1/2}\|_{\rm HS}^2
       +c_k^{-2}\sum_x h_x^2 .}                                      \tag{2}
$$

**证明。** 写 $A=TGT$，置 $L_{xa}=c_k^{-1}g_{a,x_k}$。Fischer 内积公式给出
$$
\begin{aligned}
\|M_{ThT}\|^2 &= \|h^{1/2}A h^{1/2}\|_{\rm HS}^2,\\
\langle D_{h,k},M_{ThT}\rangle &=\|h^{1/2}L T h^{1/2}\|_{\rm HS}^2,\\
\|D_{h,k}\|^2&= c_k^{-4}\sum_{x,y}h_xh_y g_{x_k,y_k}^2.
\end{aligned}
$$
若 $C_b c_k\le1/4$，由 (1) 及 $BT=C$ 得第二行至少为 $(1-2C_b c_k)\|h^{1/2}C h^{1/2}\|_{\rm HS}^2$。第三行至多为 $\|h^{1/2}C h^{1/2}\|_{\rm HS}^2+c_k^{-2}\sum h_x^2$。展开平方后，用 $C\ge A$ 逐项即得 (2)。若 $C_b c_k>1/4$，用两倍平方和界及
$\|h^{1/2}T h^{1/2}\|_{\rm HS}^2\le b^2\sum h_x^2$，增大常数即可。证毕。

因此只要 $\|h^{1/2} TGT h^{1/2}\|_{\rm HS}=O(1)$ 且 $\sum_x h_x^2=o(1)$，可取 $k\to\infty$ 足够慢，使 (2) 右边趋零。固定 $k$ 的伴随交换误差也按 $O(c_k^{-2}\sum_x h_x^2)$ 控制，见[局部算子](diagram/fock.md)。若需有限维向量，可在每一步把 $L$ 取到足够大。本文不用无限维态的存在。

## 立方窗的低频读数

取边长 $R$ 的立方体 $Q$，$T=\lambda I+\beta\operatorname{Adj}/2$，$\operatorname{Adj}$ 为最近邻邻接，$\lambda\ge3\beta>0$。工作在包含 $Q$ 及相邻点的自由盒，也可以先取自由态二点极限再以自由盒逼近。设
$$
b_Q=\|G_{QQ}\|_{\rm HS},\quad h=I_Q/b_Q,\quad a=\lambda+3\beta .
$$
假定 $|Q|/b_Q^2\to0$，并且把 $Q$ 扩成边长 $3R$ 的同心盒后，$G/b_Q$ 在格子常值函数表示下于 Hilbert–Schmidt 范数相对紧。这里每个标准基向量对应小格上 $L^2$ 范数为一的指示函数，小格边长 $1/R$。在此假设下
$$
\|D_{h,k}-a^2 M_h\|\longrightarrow0                                \tag{3}
$$
对上述慢增的 $k$ 成立。并且若 $\mathcal P_s$ 是把 $Q$ 各边等分成 $s$ 段后的小块平均投影，在窗外取零，便有
$$
\lim_{s\to\infty}\limsup_{R\to\infty}
\left\| D_{h,k}-
 \frac{a^2}{2}\sum_{B}
   (d_{f_B,X}^2+d_{f_B,Y}^2)P\right\|=0,\qquad
 f_B=\frac{1_B}{\sqrt{|B| b_Q}}.                                    \tag{4}
$$
边长不能整除时用相差至多一的整数段。极限只沿满足假设的尺度列。

证明时写 $S=T h^{1/2}$、$U=a h^{1/2}$。相对紧性使归一化矩阵在任一变量上平移固定格数的差趋零，因 $L^2$ 平移强连续且在紧集上一致。$S-U$ 的列是这些平移差的固定线性组合，于是
$$
\|(S-U)^\top G(S-U)\|_{\rm HS}=o(1),\qquad
\|S^\top G S\|_{\rm HS}+\|U^\top G U\|_{\rm HS}=O(1).
$$
用 $\|M_H\|=\|G^{1/2}H G^{1/2}\|_{\rm HS}$，并对
$SS^\top-UU^\top=(S-U)S^\top+U(S-U)^\top$
两项分别用
$\|AB^\top\|_{\rm HS}^2\le\|A^\top A\|_{\rm HS}\|B^\top B\|_{\rm HS}$，再用 (2) 即得 (3)。若 $T$ 另有一个支持于扩盒、算子范数趋零的非负 Gram 项，且行和仍一致有界，以上证明不变，只须对扰动后的 $G$ 使用相同紧性假设。

最后，$b_Q^{-1}\|(I_Q-\mathcal P_s)G(I_Q-\mathcal P_s)\|_{\rm HS}$ 在 (4) 的迭代极限中趋零，这是分块平均对 $L^2$ 紧集的一致逼近。由于
$\sum_B f_B f_B^\top=\mathcal P_s/b_Q$，在原两副本中展开导数即得 (4)。

在同窗四点亏损趋零的假设下，(4) 右侧的 $X$ 项与 $Y$ 项对每个固定分割渐近正交，条件是总测试的方差归一化与该分割相容。式 (4) 使得两组分别可读的克隆算子也必须逼近这两个正项的和。这里没有从这种同时逼近推出矛盾。对一般非负向量，正交与共同逼近相容，仍需使用算子或匹配的附加结构。
