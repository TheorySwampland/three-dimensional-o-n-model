# 同一条折叠路径上的严格四点下界

**研究推导，待复核。** 在[星形绕行](star.md)的有限零场铁磁 XY 图上，度数至多 $D$，非零耦合在 $[j_-,j_+]$，$j_->0$。本页把其中的距离指数换成真实的普通一访量。记单位圆自旋为 $z_i$，$Z_f=\sum_y f_y z_y$，$f$ 是任意实表，
$$
 G_{ij}=\mathbb E z_i\bar z_j,\qquad
 H_{ac}(y)=\mathbb E z_a z_c\bar z_y^2,\qquad K_{iy}=H_{ii}(y).
$$
有常数 $\eta>0$ 只依赖 $D,j_-,j_+$，使
$$
 \boxed{\qquad
 L_{ac}(f):=G(a,f)G(c,f)-\tfrac12\mathbb E z_a z_c\bar Z_f^2
                 \ \ge\ \eta\sum_y H_{ac}(y) f_y^2 .
 \qquad}                                                           \tag{1}
$$
特别在 $a=c=i$ 时对 $f-G(i,f)\delta_i$ 应用 (1)，得到
$$
 \boxed{\qquad G(i,f)^2-\mathbb E z_i^2\bar Z_f^2
       \ge 2\eta\left((f_i-G(i,f))^2+\sum_{y\ne i}K_{iy} f_y^2\right).
        \qquad}                                                     \tag{2}
$$
固定有限支撑实表，可在等强最近邻全格上沿任意自由盒穷竭取极限。

## 折叠展开中的乘积空间

采用[四点核的 Gram 表示](../../embedding/gram.md#一条跨色开迹给出的-gram-表示)，用 $\omega=(a=x_0,\ldots,x_n=c)$ 表两副本中已披露的第一套开迹的顶点串，$h_x$ 为 $x$ 出现的次数。起终点同址时包括 $n=0$。写
$$
  b_\omega=\frac{\prod_{l=1}^n J_{x_{l-1}x_l}}
                        {Z(\mathbf1)^2\prod_x h_x!},
$$
$Z(q)$ 为边强 $\sqrt{q_iq_j}J_{ij}$ 的角配分。给定顶点串，作下列**独立**抽取。

* 给每步另取等概率的两个方向，称为第二套方向，全部的外电荷记为 $s$。取 $r=(a+c-s)/2$，顶点名也表示单位电荷。
* 给 $h_x>0$ 的每点取一枚 $q_x$，密度为 $h_x(1-q_x)^{h_x-1}$ 于 $(0,1)$。其余 $q_x=1$，记 $p_x=\sqrt{q_x}$。

用 $Z_q(\gamma)=Z(q)\langle e^{\mathrm i(\gamma,\theta)}\rangle_q$ 表带荷角配分，记实函数
$$
         A_f=\sum_b f_b p_b Z_q(r-b),\qquad A^{(y)}=A_{\delta_y}.
$$
在每条顶点串自己的乘积概率上取范数，有
$$
                         L_{ac}(f)=\sum_\omega b_\omega\|A_f\|_2^2 .
                                                                    \tag{3}
$$
具体地，每步的 $J/2$ 乘第二套方向的两种取值，上式改成 $J$ 乘均匀方向。每点的配对积分除以 $(h_x-1)!$，改为上述概率后外留 $1/h_x!$。同边多次经过时，按次序选择已披露的编号副本，恰消去从总边阶乘至余边阶乘的全部下降因子。这里的乘积概率是展开 (3) 的参考测度，尚未乘上平方。

## 局部的线性读数

预先给每个点的邻点排序。称 $\omega$ 在 $y$ 有指定绕行，是指从第一次到达 $y$ 起，接下来的 $2\deg y$ 步依次为对所有 $u\sim y$ 的 $y,u,y$。若 $y$ 孤立，只要求到过 $y$。固定整数 $M$，只选有此绕行且 $h_y\le M$ 的点。每个入选点有一组局部变量，即 $q_y$ 与该绕行上各步的第二套方向。暂固定其余变量。

在绕行的第二套方向中，基准选择是每次去回恰好反向，故星形对 $s$ 的贡献为零，记此时 $r=y+\gamma$。对于每个 $u\sim y$，只把 $y,u,y$ 的两个方向改为外电荷 $2(y-u)$ 的选择，使 $r=u+\gamma$。令 $A_f^{[w]}$ 表在 $r=w+\gamma$ 这个指定模式上的 $A_f$，$w=y$ 或 $w\sim y$。有
$$
  \left(\partial_{q_y}+\frac{\gamma_y}{2q_y}\right)(p_y A_f^{[y]})
                  -\tfrac12\sum_{u\sim y}J_{yu}p_u A_f^{[u]}
                         = f_y Z_q(\gamma).                        \tag{4}
$$

为证 (4)，在该式的角积分中用 $\zeta_j=p_j e^{\mathrm i\theta_j}$，$E=\sum_{i<j}J_{ij}\operatorname{Re}(\zeta_i\bar\zeta_j)$。在 $y$ 的角上分部有
$$
    \partial_{q_y}\int\zeta_y B\,d\theta_y
                     =\int\partial_{\bar\zeta_y}B\,d\theta_y .
$$
取 $B=e^{E+\mathrm i(\gamma,\theta)}\sum_b f_b\bar\zeta_b$。角荷的导数给 $-\gamma_y/(2\bar\zeta_y)$，即左边的修正，能量导数给相邻各项。最后对其余角积分，便得 (4)。

取非负光滑 $\phi$ 紧支于 $(1/4,3/4)$，Lebesgue 积分为一。定义从整个乘积空间到去掉本组变量的空间的算子
$$
 \mathcal D_y A=\int_0^1\left[
     \left(-\phi'(q_y)+\frac{\gamma_y}{2q_y}\phi(q_y)\right)p_y A^{[y]}
         -\tfrac12\sum_{u\sim y} J_{yu}\phi(q_y)p_u A^{[u]}
                     \right]dq_y .
$$
对任意 $A$，各 $A^{[u]}$ 只是在已指定的方向模式上取值。由于 $|\gamma_y|\le h_y+2$，局部变量的密度在所用区间与各模式上有统一正下界，故 $\|\mathcal D_y\|\le C_M$。按 (4)，
$$
           \mathcal D_y A_f=f_y\,\mathcal D_y A^{(y)},\qquad
           \mathcal D_y A^{(y)}
                         =\int \phi(q_y)Z_q(\gamma)\,dq_y.           \tag{5}
$$

## 同时取许多星形

取入选点的任一独立集 $I$。这些星形没有公共步，且每个 $\mathcal D_y$ 的系数不依赖其它入选独立点的局部变量。确实 $p_u$ 至多用到邻点，$\gamma_y$ 只读 $y$ 上的外腿及入射方向。固定所有局部组以外的变量后，$\mathcal D_y$ 是第 $y$ 个因子上的有界线性泛函，其余因子取恒等。记 $P_y$ 为该泛函核的正交补投影，泛函为零时取零投影。不同 $P_y$ 交换，且
$$
       P_y A_f=f_y P_y A^{(y)},\qquad
       P_z P_y A_f=0\quad(y\ne z\text{ 均在 }I).
$$
第二式因为 $P_z A^{(y)}=0$。所以各 $P_y A_f$ 相互正交，其和是 $A_f$ 在这些像空间之和上的投影。由 (5)，再把已固定变量积分回去，
$$
       \sum_{y\in I} f_y^2\|\mathcal D_y A^{(y)}\|_2^2
                       \le C_M^2 \|A_f\|_2^2 .
$$
按至多 $D+1$ 色分成独立集，代入 (3)，得到
$$
        L_{ac}(f)\ \ge\ \frac1{(D+1)C_M^2}\sum_y f_y^2 T_y,\qquad
        T_y=\sum_{\omega:\ y\ {\rm 入选}} b_\omega
                                  \|\mathcal D_y A^{(y)}\|_2^2 .       \tag{6}
$$
这一步没有为不同点分别使用整份四点量。

## 在穿过的点插入星形

固定 $y$，把 (3) 用在 $\delta_y$ 上，故余下的展开逐项非负。先在原有四标签的配对图上保留以下情形。

* 在第一套方向的配对中，位于 $y$ 的额外两枚腿直接相配。
* 剩下的 $a\to c$ 开迹到过 $y$。

固定带编号的总边表 $m$，用[定向数](../../switch/identity.md#拆点与一次访问)记 $n=N_{a-c}$ 和 $b=N_{a+c-2y}$。第二套方向有 $b$ 种。第一套有 $n$ 种，给定直接相配后，剩余配对仍然均匀，其开迹到 $y$ 的份额正好为 $b/n$。直接相配的份额为 $1/(d_y+1)$，其中 $d_y$ 为 $y$ 的原边和 $a,c$ 腿的总度数的一半。于是这一部分权为
$$
                         \left[\frac{b^2}{d_y+1}\right],
 \qquad [P]=Z(\mathbf1)^{-2}\sum_m\prod_e\frac{(J_e/2)^{m_e}}{m_e!}\,P(m).
$$
当 $n=0$ 时也有 $b=0$。端点重合时保持各端头的标签，计算相同。

按[两副本公式 (1)](../../switch/identity.md#定向数)，$[b^2]=H_{ac}(y)$，其总边表来自一份源 $a+c-2y$ 的物理流及一份真空流。只要 $H_{ac}(y)>0$，按此项归一后，由[有源边重数 (3)](../../large-charge/shellpower.md#有源度数对荷数的依赖)，所有接到 $B_y=\{y\}\cup\{u:u\sim y\}$ 的边的合计重数有统一指数矩。该单边证明只用每边强度上界及正荷总数，合并的边数至多 $D(D+1)$。取充分大的固定 $M_0$，把合计重数限在 $M_0$ 以内后，至少保留 $[b^2]$ 的一半，且 $d_y+1$ 一致有界。因此以上直接配对、开迹到达且合计重数受限的权至少为 $c H_{ac}(y)$。

在这部分中披露第一套开迹及对应的第二套方向。原步列记为 $\omega_0$，原余荷记为 $r_0$。每个 $x\in B_y$ 的访问次数至多 $M_0+2$。在 $A^{(y)}=p_y Z_q(r_0-y)$ 的平方中只取余边仍满足上述重数上界的项，去掉直接配对要求只会放大。具体地，披露后余图的阶乘积分与按原边表先截断相容，因为余图的各项保留了未披露的逐边重数。也可在两份 $Z_q$ 中**分别**保留接到 $B_y$ 的边合计至多 $M_0$ 的项，这进一步放大。记这种截断为 $Z_q^\circ$。遂有
$$
     \sum_{\omega_0:\ \omega_0\ni y,\
                \max_{x\in B_y}h_x\le M_0+2}
        b_{\omega_0}\ \mathbb E\!\left[q_y Z_q^\circ(r_0-y)^2\right]
                                      \ \ge\ c H_{ac}(y).           \tag{7}
$$

现在只在 $\omega_0$ 第一次到达 $y$ 时插入指定绕行，再接上原步列，得到 $\omega$。给定 $y$ 可由删除首次到达后的 $2\deg y$ 步恢复原串。各点增加的访问次数都在 $B_y$ 中，所以 $b_\omega\ge c' b_{\omega_0}$。取 $M=M_0+D+2$，该 $y$ 已入选。绕行以外的方向保持时，(5) 中的 $\gamma$ 恰为 $r_0-y$。

在新步列中，$B_y$ 以外的变量有原来的分布。把各邻点的新 $q_u$ 取到 $[1/4,3/4]$ 内有统一正概率，$q_y$ 已用 $\phi$ 在同一区间内积分。给定其余变量，$Z_q^\circ(\gamma)$ 的每一项在 $B_y$ 的半径因子都是非负幂，次数总和至多 $2M_0$。所以新半径下的 $Z_q(\gamma)$ 至少是**任意旧局部半径**下 $Z_q^\circ(\gamma)$ 的一个统一正常数倍。此处用的是展开系数非负，无须控制给定任意背景荷的配分比。于是
$$
          b_\omega\|\mathcal D_y A^{(y)}\|_2^2
                \ge c'' b_{\omega_0}\,
                    \mathbb E[q_y Z_q^\circ(r_0-y)^2].
$$
按 (7) 求和得 $T_y\gtrsim H_{ac}(y)$。若该二荷量为零则直接成立。代入 (6) 即证 (1)。
