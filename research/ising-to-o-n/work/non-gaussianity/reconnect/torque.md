# 变轴二阶恒等式要求一项严格负的三桥读数

**研究推导，待复核。** 任意有限零场铁磁球面图，固定整数 $N\ge3$。三根正交实轴 $X,Y,Z$ 均含 $\sqrt2$，$V_{ij}=\langle X_i X_j\rangle$。取实表 $\theta$、非负磁窗 $f$，令
$$
 \begin{aligned}
   A_{ij}&=\tfrac12 J_{ij}(\theta_i-\theta_j),\qquad
   M_X=X^{\mathsf T} A Y,\qquad M_Z=Z^{\mathsf T} A Y,\\
   H_f(i,j)&=\langle X_f X_i Z_f Z_j\rangle,\qquad
   B_f=\sum_{i,j} f_i f_j V_{ij}(\theta_i-\theta_j)^2 .
 \end{aligned}
$$
$J_{ij}$ 为原单位向量点积的作用强度，每条边只在作用中计一次。$A$ 取全部有向位置对，$A_{ii}=0$。

这里用到的逐点转角是[横坐标上的双参数分部](../elliptic/space.md#两个独立的旋转参数)的确定系数情形。[整点向量版](../elliptic/forecast/vector.md#光滑三角场)也可给出下文 (1)。下面单列其三桥形式，并在 (4) 中扣除全部指定的线性磁响应。

## 有限图等式

写 $i<j$ 表一条无向边只计一次。则
$$
 \boxed{\qquad
   2\langle X_f Z_f M_X M_Z\rangle
           =\sum_{i<j} J_{ij}(\theta_i-\theta_j)^2 H_f(i,j)-B_f .
         \qquad}                                                       \tag{1}
$$
左端除以二就是
$$
         \sum_{i,j,k,l} A_{ij} A_{kl}\,\Pi(fi;fk;jl) ,
$$
三个不同实色指定三条桥。这里 $Y$ 两端分别邻接 $i,k$，保留前两条桥各自起于 $f$ 的那端。

把第 $i$ 点的 $X,Y$ 旋转 $t\theta_i$。作用的一阶导数为 $M_X$，二阶导数为
$$
     -D=-\frac12\sum_{i<j}J_{ij}(\theta_i-\theta_j)^2(X_i X_j+Y_i Y_j).
$$
在配分不变的积分中插入 $X_f^2-Z_f^2$。旋转改至读数后，均值是
$\sum_{ij} f_i f_j V_{ij}[\cos(t(\theta_i-\theta_j))-1]$。比较二阶导数得
$$
    \langle (X_f^2-Z_f^2)(M_X^2-D)\rangle=-B_f.
$$
$X,Z$ 的共同转角给
$\langle (X_f^2-Z_f^2)M_X^2\rangle=2\langle X_f Z_f M_X M_Z\rangle$。
这是对两对向量 $(X_f,Z_f),(M_X,M_Z)$ 作 $\pi/4$ 旋转，比较两个平方差的乘积即可。$D$ 的 $Y$ 项消去，另一个平方差乘 $X_i X_j$ 同样旋转，给 $2H_f(i,j)$。这就得到 (1)。

## 只用可积二荷纪录

取三维最近邻[周期磁化率端点](../../continuity/endpoint.md)，先送偶周期热力学极限。取[牛顿平台](../plateau/selector.md)的可积纪录，且 $Rb_R\to0$。取非负非零光滑紧支 $F$ 和实光滑紧支 $\vartheta$，令
$$
         f_i=F(i/R)/(R^3\sqrt{g_R}),\qquad\theta_i=\vartheta(i/R).
$$
$\vartheta$ 在 $F>0$ 处不恒定。则
$$
 \boxed{\qquad
      \lim_R\langle X_f Z_f M_X M_Z\rangle
          =-\frac12\iint F(x)F(y)G(x-y)
                    (\vartheta(x)-\vartheta(y))^2dx\,dy <0 .
        \qquad}                                                       \tag{2}
$$
确实 $B_f$ 是固定磁窗间二点的线性组合，直接取极限。补偿项只须估计总量。对 $i\sim j$ 用[移动单个实标签](../twoplane/current.md#移动单个实标签)得 $0\le H_f(i,j)\lesssim H_f(i,i)$。取非负光滑紧支 $h$ 覆盖涉及的端点，$h\ge1$ 于 $\vartheta$ 支撑的固定邻域。有
$$
    \sum_i h(i/R) H_f(i,i)
        =\left\langle X_f Z_f\sum_i h(i/R)X_i Z_i\right\rangle
                      \lesssim R^3 b_R
$$
由磁四点与[光滑张量二阶界](../polar/moment.md#极限的乘积)。故 (1) 的边和是 $O(R b_R)$。这里不需要 $\nabla\vartheta$ 与 $F$ 分离，也不要求两磁腿处于同一半空间。

## 固定一根实轴的符号图

给定全部 $|Y|$ 和三轴外的全部坐标。令 $\widehat V$ 是条件 $X,Z$ 平面图的二点，$\widehat H_f$、$\widehat S_f$ 分别为该图的 $H_f$ 和
$$
      \widehat S_f(i,j)=\widehat V(f,i)\widehat V(f,j)
                                        -\widehat H_f(i,j).
$$
按[同号两腿的半正定性](../spur/mixed.md#同号两腿的双线性型)，$\widehat S_f\succeq0$。$C$ 表此时独立的条件 Ising 图的 $Y$ 二点，含其已给定的绝对值。则在有限图上
$$
 \begin{aligned}
 \langle X_f Z_f M_X M_Z\rangle
     &=\mathbb E\widehat V(f,A Y)^2
                    -\mathbb E\operatorname{Tr}(\widehat S_f A C A^{\mathsf T}).
 \end{aligned}                                                        \tag{3}
$$
这是对 $A Y$ 这个带号实窗作两次代入。故在 (2) 的条件下，第二项的迹均值必须至少比第一项大一个固定正数。即使只证这份差值的上极限不正，便足以排除该分支。式 (3) 也可用[独立的符号](sign.md#两轴的独立符号)写成对 $Y$ 各块 $d$ 的求和，每块取 $P_d=A(|Y|\mathbf1_d)$，两份被积量分别为 $\sum_d\widehat V(f,P_d)^2$ 和 $\sum_d\widehat S_f(P_d,P_d)$。

此处尚无所需的上界。原图二点的红外上界并不逐样本控制 $A C A^{\mathsf T}$，而且 $\widehat S_f$ 也依赖同一张绝对值表。不能把两个条件矩阵各自取平均以后相乘。

## 扣去线性磁响应后的局域能量

(2) 下还有更强的等式。记 $p=G*F$，$\mathcal L=-\Delta/(4\pi)$，取实光滑紧支窗
$$
         l=F\vartheta-\mathcal L(\vartheta p),\qquad
                r=G*l=G*(F\vartheta)-\vartheta p .
$$
此处 $G(x)=|x|^{-1}$。在原图令 $Y(h)$ 表实磁窗 $h$，仍含 $1/(R^3\sqrt{g_R})$。将 $A Y$ 换成下列任一带号窗
$$
        P=A Y+\sum_{a=1}^k g_a\,Y(h_a),
 \qquad (g_a)_i=\frac{G_a(i/R)}{R^3\sqrt{g_R}},
$$
其中 $G_a,h_a$ 为固定实光滑紧支窗。置
$$
        l_P=l+\sum_a G(F,G_a)h_a ,
       \qquad G(F,G_a)=\int p G_a .
$$
则
$$
 \boxed{\quad
   \lim_R\left\{
     \mathbb E\widehat S_f(P,P)-
      \mathbb E\left|\widehat V(f,P)-Y(l_P)\right|^2
       \right\}
        =\frac1{4\pi}\int p(x)^2|\nabla\vartheta(x)|^2dx .
       \quad}                                                       \tag{4}
$$
这里各期望若仍含条件量，在有限周期图先作差，再按热力学和格距的次序取极限。不需要知道两个非负项各自是否有界。(4) 给出第一项的下界，即使用任意有限个上述线性探针作修正，也不能减去右侧的局域能量。

确实，令 $g$ 表窗 $h$ 的格点单位，有限图的一次转角给
$$
      \mathbb E[\widehat V(f,A Y)Y(h)]
             =\langle X_f M_X Y_g\rangle
             =V(f\theta,g)-V(f,\theta g)
             \longrightarrow G(l,h).
$$
改用 $P$ 后，左侧极限是 $G(l_P,h)$，由普通磁四点的 Wick 极限。写 $s=l_P-l$。另对 $X_f Z_f Z_{g_a}Y(h_a)$ 作同一变轴，$Z$ 不受作用，得
$$
 \begin{aligned}
   \mathbb E[\widehat H_f(A Y,g_a)Y(h_a)]
       &= \left\langle Z_f Z_{g_a}
             [Y_{f\theta}Y(h_a)-X_f X(\vartheta h_a)]\right\rangle\\
       &\longrightarrow G(F,G_a)G(l,h_a).
 \end{aligned}
$$
于是用 (2) 及磁六点 Wick 极限，
$$
         \lim_R\mathbb E\widehat H_f(P,P)
                   =-\tfrac12 B+2G(l,s)+G(s,s),
         \qquad B=\lim_R B_f .
$$
在 (4) 左边展开平方，两项 $\mathbb E\widehat V(f,P)^2$ 正好相消。其余的极限为
$$
 \begin{aligned}
       G(l,l)+\tfrac12 B
        &=\frac1{4\pi}\int|\nabla(\vartheta p)|^2-\int F\vartheta^2 p\\
        &=\frac1{4\pi}\int p^2|\nabla\vartheta|^2 .
 \end{aligned}
$$
最后用 $\mathcal L p=F$ 作分部。即使 $\vartheta$ 在 $F$ 支撑上恒定，(4) 仍成立，且只要 $\vartheta$ 非零，局域能量仍严格正。
