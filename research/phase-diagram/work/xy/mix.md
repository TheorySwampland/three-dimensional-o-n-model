# 在二荷加权的余图上辨认一根普通源

研究推导，待复核。三维最近邻铁磁 XY。固定 $\beta_\chi\le\beta\le\beta_c$，用原模型的零场自由态记
$$
 G(i-j)=\langle z_i\bar z_j\rangle,\qquad
 K(i-j)=\langle z_i^2\bar z_j^2\rangle,\qquad z_i=e^{\mathrm i\theta_i}.
$$
这里 $K$ 是二荷二点，不是[易轴图](ward.md)中的横向核。用 $A(v)=a_{2o-v}$ 记普通单臂的一访概率。将用
$$
             \sum_v K(v)=\infty,\qquad A(v)=o(G(v)),
$$
分别见[驻留时间 (1)](../../../ising-to-o-n/work/xy-threshold/dormant/residence.md#结论)和[零融合](../../../ising-to-o-n/work/xy-threshold/zero.md#定理)。

## 两枚指定负腿

先取有限自由连通图上的正耦合，$c$ 表示归一化 Fourier 矩，用点名表示荷，暂用 $G(i,j),K(i,j)$ 表示本图相应读数。给定两枚负腿 $x,y$，允许同点。令
$$
    H(i,j)=c(i+j-x-y),\qquad S(i)=G(i,x),\qquad T(i)=H(i,i)/S(i).
$$
有
$$
 \boxed{\quad
       \frac{T(j)}{T(i)}
              \ge\frac{H(j,j)}{H(i,j)}
              \ge\frac{c(2j-i-x)}{G(j,x)}
              \ge\frac{K(i,j)}{G(i,j)} .
       \quad}                                                       \tag{1}
$$
三步通分后分别是
$$
 \begin{aligned}
 H(i,i)G(j,x)&\le H(i,j)G(i,x),\\
 H(i,j)c(2j-i-x)&\le H(j,j)G(j,x),\\
 K(i,j)G(j,x)&\le c(2j-i-x)G(i,j).
 \end{aligned}
$$
每步用[两份流的合计重数与两个方向](../../../ising-to-o-n/work/switch/identity.md#定向数)，两侧的和向荷相同，差向的定向数用 $N_{2a-b-d}\le N_{b-d}$，即[单访概率](../../../ising-to-o-n/work/infrared/sharpness/flow.md#通行点及其矩)不超过一。首步差向荷分别为 $2i-j-y,j-y$，第二步取适当顺序为 $2i-j-y,j-y$，第三步将 $K$ 写成 $c(2j-2i)$，差向荷为 $j-2i+x,j-x$。还会用到
$$
 \frac{c(3i-v-x-y)}{H(i,i)}
              \le\frac{c(2i-v-x)}{G(i,x)}\le G(i,v).                \tag{2}
$$
第一步在背景 $i-x$ 中再添 $i-y$，见[增量比较 (3)](../../../ising-to-o-n/work/xy-threshold/dormant/ladder.md#比较一个增量)。第二步用普通三角乘积。

## 混合定理

取 $\beta_n\to\beta$。在自由立方盒 $V_n\uparrow\mathbb Z^3$ 中，任取与根无关的正测度 $\lambda_n(dp,x,y)$，其中各半径 $0<p_v\le1$，$x,y\in V_n$。在边强 $\beta_n p_v p_w$ 的图上计算 (1)–(2)，用上标 $p$ 或省略。取一个正数 $c_n$，按
$$
        \frac1{c_n} p_i^2 p_x p_y H^p(i,i)\,\lambda_n(dp,x,y)          \tag{3}
$$
再对根 $i\in V_n$ 计数，使总质量为一。所有位置从根 $i$ 起算。假定每个固定窗都以趋一概率包含在盒内，窗内 $p=1$ 且 $x,y$ 都在窗外。

给定 (3) 的资料，取一份耦合 $\beta_n p_vp_w$ 的有向流，源为 $i-x$，除以 $G^p(i,x)$ 归一。则在原点附近任意固定窗，混合后的有向重数律依总变差趋于[普通单源](../../../ising-to-o-n/work/xy-threshold/arm.md#物理流的两端)。特别地，对每个固定 $v$，
$$
      \boxed{\quad
           \mathbb E\frac{c^p(2i-(i+v)-x)}{G^p(i,x)}
                     \longrightarrow A(v).
             \quad}                                                  \tag{4}
$$
括号中 $i+v$ 表示移位后的一个点。位置出盒时读数可置零。这项结论比要求 (3) 本身是普通二点加权更一般，$H(i,i)$ 可以比 $G(i,x)G(i,y)$ 小得多。

## 保留有限窗内各个源的质量

给定 (3) 的资料，在平移后的坐标用 $o$ 表示根。令
$$
 s_n(a)=\frac{p_a S(a)}{p_o S(o)},\qquad
 t_n(a)=\frac{p_a T(a)}{p_o T(o)} .
$$
对每张固定总荷一的整数表 $P$，还记 $\mathcal S^{(n)}_P$ 为该图 $P-x$ 流测度，除以真空配分和 $G^p(o,x)$，即质量为 $c^p(P-x)/G^p(o,x)$。这里 $p_a$ 指平移后的半径，这些流的外腿不乘半径。

可选取共同事件，概率趋一，要求上述窗条件对某个不停增长的窗成立，对任意固定平移也有同一性质。沿任意满足窗条件的确定性资料列，$G^p(a,b),K^p(a,b)$ 在固定位置收敛到 $G(a-b),K(a-b)$，由[有限盒与全格夹逼](ray.md#允许混合的单根识别)。因此 $s_n(a)$ 由三角乘积有固定正上下界，$t_n(a)$ 由 (1) 亦有。每个 $P$ 的流质量用[有限步移荷](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)控制，所经键都在固定窗内。各固定窗内的箭头数还有全部固定阶的一致矩界，见[固定荷数的重数界](../../../ising-to-o-n/work/switch/visit/mark.md#余荷固定时的边占用矩)。

对这些数与全部流测度的固定窗边缘，取共同子列的依分布极限，记作随机资料 $\xi=(s,t,\mathcal S)$，概率记作 $\pi$。上述确定性紧性保证可在可数个局部读数的乘积空间取极限，极限几乎处处有
$$
   s(o)=t(o)=1,\qquad \mathcal S_a(1)=s(a),\qquad
                   t(b)/t(a)\ge K(b-a)/G(b-a).                      \tag{5}
$$
并且 $\mathcal S$ 满足[单源势比较的两项条件](../../../ising-to-o-n/work/xy-threshold/dormant/potential.md#适用的单源族)。为明确这一点，有限箭头扣除公式直接用重数矩过极限。将任一 $\mathcal S_a$ 与一份独立普通真空合并，差方向均匀配对，根射线外没有双向无穷线。确实沿上述任何确定性序列，有限两端图满足[迟到访问 (5)](ray.md#允许混合的单根识别)，固定位置上的端点比有界，固定两端的极限完成性不变。于是每个固定点的迟到访问在极限消失，另有双向无穷线时用局部添边、改配接入根迹即矛盾，详见[实际配对的传递](../../../ising-to-o-n/work/xy-threshold/dormant/residual.md#实际配对的传递)。独立真空可反向，故和向也有相同结论。

改变观察根为 $a$ 时，令 $\Theta_a$ 将资料平移 $-a$，把质量 $s,t$ 分别除以 $s(a),t(a)$，全部流测度除以 $s(a)$。对任意非负测试有
$$
             \int s(a)t(a) F(\Theta_a\xi)\,d\pi=\int F\,d\pi .        \tag{6}
$$
先在有限图对有界连续柱测试计算。乘 $s_n(a)t_n(a)$ 正好把 (3) 中的根权换到 $a$，求和只漏去移位出盒的根，总质量误差趋零。两根附近同时要求某个固定窗内 $p=1$，且远端在窗外，错误质量在两种根权下都趋零。在这些事件上两种重定根的流归一因子也是准确的 $s_n(a)$，各固定读数及相应比值有界。故可取极限。最后用单调类得到 (6)。

## 平移协变的尾事件

记 $\overline{\mathcal S}_P=\int\mathcal S_P\,d\pi$，$f(a)=\int s(a)d\pi$。根测度 $\overline{\mathcal S}_o$ 是概率。若它相对于普通单源 $\mathcal Q_o$ 有非零奇异部分，取承载此部分且普通单源测度为零的尾事件。这里两律都有相同的局部条件核，故奇异部分可用尾事件承载，见[精确模式与尾事件](../../../ising-to-o-n/work/xy-threshold/dormant/residual.md#精确模式与尾事件)。同处的扣除公式保证这个尾事件对每张普通 $\mathcal Q_P$ 都零测。取逐有限修改不变版本，再对所有平移取可数并，所得事件 $E$ 也仍有这些性质，且平移不变。

逐份限制 $\mathcal S_P$ 到 $E$，所得族仍有扣除公式及与真空合并后的唯一根射线。记 $s_E(a)=\mathcal S_a(E)$，每份资料中此质量族或者处处正，或者恒零。由 (6)，
$$
             C_E(a,b)=\int s_E(a)t(b)\,d\pi
$$
在两位置共同平移下不变，$C_E(o,o)>0$。由 (5) 和 $\sum K=\infty$，可对第一族 $s_E$ 和第二因子 $t$ 用[只需一侧换位下界的势比较](../../../ising-to-o-n/work/xy-threshold/dormant/double.md#一侧给出变化下界就够)，其中换位下界取 $K(v)/G(v)$。因而
$$
                     \inf_a C_E(a,o)\ge C_E(o,o)/4>0.               \tag{7}
$$
该比较只用有限窗上的势 $s_E\le G*\nu\le4s_E$ 和近项代价 $\sum_{|v|\le L}G(v)K(v)/G(v)\to\infty$，允许忽略 $s_E$ 恒零的资料。

现在说明 (7) 与奇异性不相容。写 $\mathcal M_P=\int\mathcal S_P|_E\,d\pi$，$g(a)=C_E(a,o)$，$\delta=\inf g>0$。给定固定有限组键作任意正削弱 $J$。用 $c^J$ 表示改图中性矩，$a_P^J$ 为原普通源的有限削弱质量。用 $\mathcal M_P^J$ 表示原来的流乘相应键强比的重数幂、再除同样的真空改动比，记 $m^J(P)$ 为其质量。由[带固定背景的实际两访及局部更改 (1)、(6)、(7)](../../../ising-to-o-n/work/xy-threshold/dormant/balance.md)，取 $U=P-o$，$d=c^J(U)>0$，有
$$
 \begin{aligned}
     g_z&=m^J(U+z)/d=g(z)+O_{U,J}(G(z)),\\
     K_{oz}'&=c^J(P-z)/d=(a_P^J/d+o(1))G(z),\\
     K_{zw}'&=c^J(U+z-w)/d
                   =G(z-w)+O_{U,J}(G(z)G(w)).
 \end{aligned}                                                       \tag{8}
$$
第一行只用固定位置上的有限边改动，第二、三行由[固定中性团分离](../../../ising-to-o-n/work/xy-threshold/separation.md#固定局部更改下的短程项)。这里允许取上述尾事件的限制，因为换源、反转有限段及添边都不改变 $E$。

给出支配所用的多壳步骤。先在无背景、无削弱的 $\mathcal M_o$ 与真空的实验中，对好壳 $D_R$ 记 $d_R=\sum_{D_R}G$，$W_R=d_R^{-1}\sum_{z\in D_R} I_z$，$I_z$ 为根射线的命中指示。单访和两访给
$$
   \mathbb E W_R=d_R^{-1}\sum_{D_R}G(z)g(z)\ge\delta,\qquad
   \mathbb E W_R^2\le C\mathbb E W_R.
$$
第二式只用 $\sup_{z\in D_R}\sum_{w\in D_R}G(z-w)\le C d_R$。因此可取好壳子列令该平均趋于 $t_*\in[\delta,\infty)$。再取 (8) 之图，用 $\mathcal M_P^J$ 与中性流 $\mathcal R^J_{-U}$ 的乘积除以 $d^2$，总质量 $m^J(P)/d$。在和方向读 $I_z$。单访为 $K'_{oz}g_z$，两访至多为
$$
       \big(\sqrt{K'_{oz}K'_{zw}g_w}
              +\sqrt{K'_{ow}K'_{wz}g_z}\big)^2 .
$$
由 (8)，沿同一壳列 $\mathbb E W_R\to t_*a_P^J/d$，同壳二阶矩仍有界。令外壳先趋远，再令内壳趋远，混合二阶矩上极限至多 $t_*a_P^J/d$。事实上先访问内壳 $z$ 的项中 $G(z-w)/G(w)\to1$，背景误差再付一个内壳 $G(z)$。先访外壳的项因外壳多一个 $G(w)$ 而趋零，交叉项用 Cauchy。故取任意多片依次足够远的壳，以 $\overline W$ 表示其平均，用 $1\ge2\overline W-\overline W^2$ 得
$$
                        m^J(P)\ge t_* a_P^J .
$$
如[精确模式公式](../../../ising-to-o-n/work/xy-threshold/dormant/residual.md#精确模式与尾事件)，可将任一固定组键降到零，在任意指定重数模式上先扣除那些箭头，再使用此下界。故 $\mathcal M_o\ge t_* \mathcal Q_o$ 作为整图测度成立，与 $\mathcal M_o$ 支在 $E$ 矛盾。

因此 $\overline{\mathcal S}_o\ll\mathcal Q_o$。两者局部条件核相同，绝对连续密度为尾函数，而普通单源[尾平凡](../../../ising-to-o-n/work/embedding/association/source-tail.md#结论)。故两律相等。这给出每个局部极限的识别，固定窗重数空间可数，因而是总变差收敛。最后 (4) 的读数有 (2) 的逐图上界一，在好事件上由固定箭头扣除的矩及一致可积性得极限 $a_{2o-v}=A(v)$。证毕。
