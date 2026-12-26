# 让稀疏点对在镜像平方里同时消去

**研究推导，待复核。** 一批点对的二点可以很小。用每个端点只出现一次的复多项式测试，镜像平方中不产生同点的单位方差。由齐次实稳定性，若原态中各点对互相隔开，测试的反射范数在点对数上指数小。因此在真实桥留下的未动侧，各正端到各负端的二点不能全部很小。不需 W 或磁盒和的逐尺度倍增。

## 有限图上的消去

取任意有限零场铁磁球面，$N\ge2$，$z=s^1+\mathrm i s^2$，写 $G(a,b)=\langle z_a\bar z_b\rangle$。下列所有外腿都可乘非负权。取 $m$ 枚正腿 $A_i$ 和 $m$ 枚负腿 $B_i$，置
$$
       H_{ij}=\langle A_i B_j\rangle,\qquad
       Q(p,q)=\left\langle\prod_{i=1}^m(1+p_i A_i)
                                \prod_{j=1}^m(q_j+B_j)\right\rangle .
$$
其中 $A_i,B_j$ 分别为加权的 $z,\bar z$。$Q$ 是 $m$ 次齐次多仿射实稳定多项式，系数非负。确实按[两荷源的齐次逼近](../../continuity/cone-source.md#平面荷的逼近系数)，每枚正腿引入一个正次变量 $u_i$，每枚负腿引入一个负次变量 $v_j^{-1}$。替换成 $-\mathrm i u_i,\mathrm i/v_j$ 后由配平不改系数。清去单项式分母后是实稳定逼近。在每个 $u_i$ 上取 $(1+p_i\partial_{u_i})|_{u_i=0}$，得到零、一次两项，保持稳定，见[三变量微分界](../slow/array.md#实稳定多项式的一项微分界)。为处理负腿，若 $v_j$ 的清分母次数为 $M$，取
$$
       \frac1{(M-1)!}\partial_{v_j}^{M-1}
                         \quad\text{再置 }v_j=q_j/M .
$$
恰使无腿项乘 $q_j$，一次项保留，其余消失。取极限可在原指数中直接取零、一次系数。无腿项确保不恒为零。

假定 $H_{ii}=1$，而非对角部分开方的行和及列和均至多 $\delta\le1$。则对任意 $\varepsilon_i=\pm1$，
$$
            \boxed{\qquad
                 |Q(\varepsilon,-\varepsilon)|\le (C\delta)^m .
                  \qquad}                                          \tag{1}
$$
证明时取 $P(t)=Q(t\varepsilon,\mathbf1-t\varepsilon)$。该式常数项一，且所有根为实数。因为齐次实稳定多项式沿每个严格正向量双曲，可将起点 $(0,\mathbf1)$ 由正向量逼近，先对 $Q((\varepsilon,-\varepsilon)+s(0,\mathbf1))$ 取极限再倒转变量。于是
$$
       P(t)=\prod_{\ell=1}^m(1+t\lambda_\ell),\qquad
          \sum_\ell\lambda_\ell^2=-(\log P)''(0)
$$
允许若干 $\lambda_\ell=0$。

算 $-\nabla^2\log Q$ 在 $(0,\mathbf1)$ 的块。$qq$ 块是单位阵，$pq$ 块是 $H$。记 $r_i=\sum_jH_{ij}$，$pp$ 块的对角为 $r_i^2$。设 $M_{ij}=\sqrt{H_{ij}}$，对 $i\ne k$，该块的 $ik$ 项为
$$
     r_i r_k-\sum_{j<l}\langle A_i A_k B_j B_l\rangle ,
$$
其绝对值至多 $(M M^\mathsf T)_{ik}^2$。这是[四标签三角式](../../large-charge/labelexchange.md#三角不等式)给出的
$$
 \big|\langle A_i A_k B_j B_l\rangle-H_{ij}H_{kl}-H_{il}H_{kj}\big|
                    \le2M_{ij} M_{kl} M_{il} M_{kj}
$$
再补上 $j=l$ 项。由 $M-I$ 的行列和界，$M M^\mathsf T-I$ 的各行绝对值和至多 $3\delta$，所以 $pp$ 块的非对角行绝对值和至多 $9\delta^2$。又 $r_i-1\le\delta^2$，故在向量 $(\varepsilon,-\varepsilon)$ 上，两块单位对角的主项恰与交叉块相消，余量至多 $C m\delta^2$。于是
$$
          |Q(\varepsilon,-\varepsilon)|=\prod_\ell|\lambda_\ell|
            \le \left(m^{-1}\sum_\ell\lambda_\ell^2\right)^{m/2},
$$
即 (1)。

反过来，在任意另一张零场铁磁图 $\lambda$ 上，若 $\sum_{i,j}\langle A_i B_j\rangle_\lambda\le1/4$，则
$$
      \left|\left\langle\prod_i(1+\mathrm i A_i)
                                   \prod_j(1+\mathrm i B_j)
                          \right\rangle_\lambda\right|\ge 1/2.      \tag{2}
$$
此处不要求该图的对角归一。将所有非空项取绝对值后，和至多为 $Q_\lambda(\mathbf1,\mathbf1)-1$。而 $Q_\lambda(t\mathbf1,\mathbf1)$ 的根实负，故在 $t=1$ 的值至多是其原点导数的指数，得到 (2)。

## 留侧真实桥上的短匹配

取三维零场最近邻单位球面，固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取[指定周期极限态](../../continuity/sphere.md) $\pi$。设整格镜面为第一坐标零层，$\theta$ 为其空间反射。用[留侧桥及其入步前缀](../slow/half.md#改动一侧的完整路径)的假设，给定固定条数的普通桥，端窗总权至多一，使用未归一桥测度 $\Pi$。先取热力学上极限。已读桥段严格在负侧，$\lambda$ 表它们留下的零场余图。先取完整留侧桥；后面说明如何处理前缀。

取 $k$ 对点 $(a_i,b_i)$ 在正侧，各对均沿某根格轴相距 $s\ge1$。令 $g_s=G_\pi(0,se_1)$。要求两端的第一坐标都不小于 $C_0 k s i$，且第 $i$ 对与第 $j$ 对之间的法向间隔至少 $C_0 k s |i-j|$。$C_0$ 为充分大固定常数。则
$$
   \boxed{\qquad
       \Pi\left\{\text{留侧},\
               \sum_{i,j=1}^k G_\lambda(a_i,b_j)\le g_s/4\right\}
                             \le C e^{-c k}.
          \qquad}                                                   \tag{3}
$$
这里 $G_\lambda(a,b)=\lambda(z_a\bar z_b)$，并非单实轴单位。

证明时在正侧用局部插入
$$
       U=\prod_{i=1}^k(1+\mathrm i z_{a_i}/\sqrt{g_s})
                              (1+\mathrm i\bar z_{b_i}/\sqrt{g_s}).
$$
由 (2)，在所述事件上 $|\lambda(U)|\ge1/2$。另一方面，$U\,\theta\bar U$ 在原图的期望正是 (1) 中 $m=2k$ 时的值乘一个模一常数。正侧各正、负点取 $a_i,b_i$，镜像侧反过来取 $\theta b_i,\theta a_i$，权均取 $1/\sqrt{g_s}$。取 $\varepsilon$ 在正侧为一，在镜像侧为负一。确实乘出负腿中的常数后，多项式为 $Q(\mathrm i\varepsilon,-\mathrm i\varepsilon)$，可用齐次性去掉 $\mathrm i$。

在热力学极限中每个对角项都是一。对非对角项，由轴向反射 Cauchy 及[逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)，同侧有 $H_{ij}\lesssim(C_0 k |i-j|)^{-1}$，异侧有 $H_{i,j'}\lesssim(C_0 k(i+j))^{-1}$。故非对角项开方的行和、列和均为 $O(C_0^{-1/2})$。取 $C_0$ 足够大，(1) 给出 $\pi(U\,\theta\bar U)\le e^{-2ck}$。

用[留侧路径的反射平方](../slow/half.md#改动一侧的完整路径)及 Cauchy，
$$
                  \int_{\rm 留侧}|\lambda(U)|\,d\Pi
                         \lesssim \pi(U\,\theta\bar U)^{1/2} .       \tag{4}
$$
这一步适用于任意有界复局部插入，先在有限偶周期盒同时给定镜面和对面。真镜面上原条件均值的平方范数是所写的镜像期望；留侧整批已读路径在该面产生的密度，其二阶范数由原桥数界控制。$U$ 的普通一致范数可随 $s,k$ 很大，但在热力学上极限以前参数固定，(4) 右侧不含该范数。于是得 (3)。

若入步前缀恰停在第一坐标零层而尚未付入点停留，删去末次入边，此前部分就是以入边起点为终点的完整留侧桥。按[任意选择前缀](../slow/half.md#任意选择前缀和探针)所用的最后一步，余段质量至多常数。因而允许至多 $R^A$ 个预定位置、格面、探针组和前缀终边，允许除以至少 $R^{-A}$ 的筛选质量。对于任意固定 $M$，取 $k=\lceil C_{A,M}\log(2+R)\rceil$，便可同时排除所有候选组违反 (3) 的事件，例外概率为 $O(R^{-M})$。这是对全体交叉和的控制，其中不保证恰由原来的 $k$ 个对角对承担质量。
