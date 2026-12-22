# 检验每多一枚真空圈可向前推进 N 阶

**研究推导，待复核。** 加强[真空删圈判据](palm.md)的有限阶版本。取其中 $N\ge3$ 的条件。若只假设[正向上冲 (2)](palm.md#一种带标记的真空抽样)对 $1\le p\le k$ 成立，则
$$
 \boxed{\qquad
      \int\left|\int L^n\,d\mu^q_{fg}
                       -n!\alpha^n\langle f,G(vG)^n g\rangle\right|
                      d\Xi_p\longrightarrow0
           \qquad\left(p+\left\lfloor n/N\right\rfloor\le k\right).
        \qquad}                                                     \tag{1}
$$
特别 $k=1$ 时，只检验一枚二访闭圈删除后的普通磁窗，原图就到 $2N-1$ 阶。$k=0$ 是原有的低阶结果。以下把[三次单位根](../driven/triad.md#没有两枚标记的被动圈)用在给定真空圈后的图上。要使 $N$ 种颜色都可同时用，先核实多平面的有限磁阶。

## 同一纵轴和多种横向零向量

在任一固定平方半径的无场图上取 $Y$ 为第一实色。其余分量组成向量 $\mathbf Z$，各带 $\sqrt2$。取任意有限个方向
$$
                   \xi_{u}(x)=Y_x+\mathrm i\,u\cdot\mathbf Z_x ,
                         \qquad u\in\mathbb R^{N-1},\quad |u|=1 .
$$
各腿的 $u$ 可不同。对固定 $h\ge0$，任意 $d$ 枚这种腿的逐次插入
$$
              M_j(t)=\left\langle e^{tY(h)}
                        \prod_{i\le j}\xi_{u_i}(x_i)\right\rangle_q
                          \qquad(0\le j\le d)
$$
具有[平面有限阶引理](../tensor/flag.md#按固定标签逐次加一条腿)所用的三条性质。

1. Taylor 系数均为实非负，且奇偶随 $j$。实配对的腿之间内积是 $1-u_i\cdot u_l\ge0$，与 $Y$ 的内积为一。任意自旋重复均可。
2. 各 $M_j$ 在开右半平面无零点或恒零。事实上把每枚腿的源参数 $\lambda_i$ 独立，先给所有点加任意小的正 $Y$ 轴源。若 $\Re\lambda_i>0$，每点磁场新增纵向实部是该点的 $\sum_i\Re\lambda_i$，新增横向虚部模至多此值。由[球面锥管及多项式逼近 (1)](../../continuity/cone-source.md#实铁磁图)，这是标准右半平面多项式稳定逼近的特化。逐次偏导、代零、再撤去小正源仍有此性质。
3. 若前后两项不恒零，则 $\Re(M_j/M_{j-1})\ge0$ 于开右半平面。对前 $j-1$ 条腿偏导特化后，沿第 $j$ 个变量取对数导数，由其单变量多项式的根都在左闭半平面得到。总可以先按连通图、各相关点半径正且 $h$ 严格正处理，各中间项于是都不恒零，因为每条腿可直接在该点与纵源相接。沿图列可用任意小正源逐图逼近，使原来非零的末项及空项在所需复紧集上以所需精度不变。

所以若 $M_0\to P$ 是无零点的高斯指数，$M_d(1)>0$，则 $M_d(t)/(M_d(1)P(t))$ 的任一极限都是次数至多 $d$ 的多项式。对奇亚纯正实部比的[有限极点论证](../tensor/flag.md#线性项和有限个极点)原样适用，$u_i$ 可随图和标签改变。此处重要的是所有平面共用纵轴。

## 余图上允许任意复对角矩阵

取基底 $Y,Z_1,\dots,Z_{N-1}$，记
$$
 D_j=\tfrac12\sum_i v_i(Y_i^2-Z_{j,i}^2),\qquad
       T=\operatorname{diag}(1,t_1,\ldots,t_{N-1}),\quad
       1+\sum_jt_j=0,\qquad
       D_T=-\sum_jt_j D_j .
$$
在[固定 $p$ 的磁源证明](polynomial.md)中，可以把 $D$ 换成 $D_T$。首先对每个 $D_j$，[归一磁源界 (2)](polynomial.md#归一磁源下的共同上界)都成立，因为 $\Xi_p$ 是无色测度，在去掉指定圈后的图上可重选 $X,Z$，或直接用余图保持 $Y$ 的转动。故 $D_T-Q_m=-\sum_jt_j(D_j-Q_m)$ 也满足同一类界，允许常数依赖 $T$。

其次看[有限磁阶 (4)](polynomial.md#余图上只取一个平面)。展开每个 $D_j$ 为两种平方零向量之和。对 $D_T^r$ 允许复系数，取系数绝对值后由 $(\sum_j |t_j|D_j)^r$ 的同种展开上控。后一展开各项的带非负纵源读数非负，由上节可逐项使用有限磁阶，且总费用仍有一致二阶界，按各 $D_j$ 的固定高矩及 Hölder 即得。于是有界多项式消去法对 $D_T$ 完全适用。在 $\Xi_p$ 下有
$$
       \int\left|[u^n]\left\langle
                  (Y(f)Y(g)-b(u))e^{uD_T}\right\rangle_q\right|d\Xi_p
                          \to0 \qquad(n\ge0),                        \tag{2}
$$
$P(h)$、$Q_m$ 与 $b(u)$ 都没有改动，因为 $T$ 的 $Y$ 特征值仍为一。末步取绝对值可用复相位筛选，或分开实部和虚部。

## 每张余图上都没有少于 N 枚标记的被动圈

令 $t_j=e^{2\pi\mathrm i j/N}$。单枚被动圈的非空权是
$$
        \psi(u\ell)=\tfrac12\sum_{r\ge1}
                           \operatorname{tr}(T^r)\frac{(u\ell)^r}{r!}
                    =\frac N2\sum_{l\ge1}\frac{(u\ell)^{Nl}}{(Nl)!}.
$$
实配对或逐坐标的行列式展开给出
$$
 \begin{aligned}
  &\big\langle(Y(f)Y(g)-b(u))e^{uD_T}\big\rangle_q\\
  &\quad=\sum_{j\ge0}\frac1{j!}
       \int\prod_{a=1}^{j}\big(\psi(u\ell_a)\,\mathcal L(dT_a)\big)
              \frac{B(q')}{B(q)}\big(k_{q'}(u)-b(u)\big),
       \qquad q'=q-\sum_a T_a .
 \end{aligned}                                                       \tag{3}
$$
其中 $T_a$ 是圈时间表，$k_{q'}(u)$ 是[实际时间的形式级数](palm.md#从物理二色读数到实际时间)。主路仍取特征值一。只按固定阶读 (3)。

按 $n$ 归纳证明 (1)。在 (3) 的 $n$ 次系数中，含 $j\ge1$ 枚新圈的项只用更低的次数 $n'=n-\sum_a N l_a$。在原 $\Xi_p$ 的一份指定表有 $b\le p$ 枚圈，加入新圈后，$b+j+\lfloor n'/N\rfloor\le k$。将所有圈的额外幂先截断，只留每圈二次权。合并后的积分属于 $\Xi_{b+j}$ 的一项，故由归纳假设，所乘的 $[u^{n'}]\big(k_{q'}-b\big)$ 在绝对值积分下趋零。

说明额外幂及尾部。对每圈两访的合并测度，多乘任意固定个 $\ell_a$ 的幂及余图普通桥任意固定次时间，其积分一致有界。将奇数幂向上或向下放大至偶数幂，合并后的圈表就是某个 $\Xi_l$ 的一项。新桥时间取 $d$ 阶时，上界由
$\langle Y(f)Y(g)D^{2l+d}\rangle_\mathbf1$ 乘固定常数给出，因为 $D=(Y^2-Z^2)/2$ 的展开在主路及所有非零被动圈上的标记系数非负。该全矩由原图磁和张量高矩控制，完全不要求对 $l>k$ 另有 (2)。故截断可撤。现在 (2)、(3) 只剩 $j=0$，得 (1)。

例如 $N=3$ 时一枚二访圈的检验给原图五阶，$N=4$ 给七阶。由 (3)，在原图若首个未定阶 $n=N$ 的时间矩确有偏差，偏差恰为
$$
       -\frac N2\int \ell^N
               \big(V_q(f,g)-G(f,g)\big)
                    \frac{B(q)}{B(\mathbf1)}\mathcal L(dT)+o(1),
        \qquad q=\mathbf1-T,\quad V_q(f,g)=\langle Y(f)Y(g)\rangle_q .
$$
此式与 (1) 均未证明[单样本检验](sample.md#不给开放路的试验)自动成立。
