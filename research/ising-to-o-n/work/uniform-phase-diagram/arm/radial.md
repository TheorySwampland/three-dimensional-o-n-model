# 用高斯向量的长度控制正场 XY 键能

任意有限简单图，最大度数有界，XY 单位自旋 $s_i=(X_i,Y_i)$，非零边强 $J_{ij}$ 在正紧区间，齐次实场 $0<h\le1$ 沿 $X$。记 $C_{ij}=s_i\cdot s_j$，$E$ 为边集。以下为研究证明，待复核。

## 结论

对任意实数边权 $b$，
$$
       \boxed{\qquad
          \operatorname{Var}\sum_{ij\in E} b_{ij} C_{ij}
                     \le C h^{-2/3}\sum_{ij\in E} b_{ij}^2 .
              \qquad}                                                \tag{1}
$$
常数只依赖度数和边强范围。这里用[同号荷亏损的对角下界 (1)](diagonal.md)。通过增加高斯向量，能在恰好两分量时用到[隐去整个平面的平方方法](../../center-kernel/projection.md)。测试读的是新增向量的长度，它的条件均值含有原图键能。方差式在径向变量中不直接带质量项，需要从同号荷亏损中取出一段长度区间上的控制。

## 一　同时替换互不相交的边

先设 $b$ 支在一份匹配 $I$。用 $i$ 编号其中的边，端点为 $u_i,v_i$，记 $a_i=\sqrt{J_{u_iv_i}}$。将这些边从作用中去掉，给每条边增加一个以标准二维高斯为先验的向量 $G_i$，并加上作用
$$
              G_i\cdot\{a_i(s_{u_i}+s_{v_i})+c h e_X\}.
$$
选固定 $0<c<1$ 使 $c a_i\le1/2$。将两个原端点的直接场均降为 $(1-c a_i)h$。积分高斯，原图作用恰好恢复到一个加性常数。写
$$
                     x_i=|G_i|^2/2,\qquad R_i=\sqrt{2x_i}.
$$
给定 $x$ 后，所有角都是同向非负场下的圆周模型。原顶点半径为一，新增点半径为 $R_i$。用 $T_k,Z_k$ 表示两轴上的**带半径**投影，$k$ 在全图上取值。给定 $x$ 的读数为
$$
      m_k=\langle T_k\rangle_x,\quad
      M_{kl}=\langle T_kT_l-Z_k Z_l\rangle_x,\quad
                              D=mm^{\mathsf T}-M .
$$
有 $m_k,M_{kl}\ge0$，$D\succeq0$。给定任意 $x$，在满足 $1\le x_i\le2$ 的新增点上应用[对角下界](diagonal.md#结论)。每个这样的点周围的两条新边有效强度为 $R_i a_i$，其两个邻点接触的其它边均为原边，因为 $I$ 是匹配。故对任意全图向量 $g$ 都有
$$
                 g^{\mathsf T}Dg
                        \ge c_1\sum_{i\in I}
                            \mathbf1_{\{1\le x_i\le2\}}M_{ii}g_i^2 . \tag{2}
$$

## 二　长度变量的两次分部

记 $p(x)$ 为 $x$ 的联合密度，正比于 $\exp(-\sum x_i)$ 乘条件角配分。$i$ 只取新增点，$\partial_i=\partial_{x_i}$，$j$ 为任意顶点。则
$$
 \begin{aligned}
       \partial_i(p m_i)&=p(c h+a_i m_{u_i}+a_i m_{v_i}-m_i),\\
       \partial_i(p M_{ij})&=p(c h m_j+a_i M_{u_i j}+a_i M_{v_i j}
                                                  -M_{ij}) .
 \end{aligned}                                                       \tag{3}
$$
为见此，先固定其余角，将 $T+\mathrm i Z$ 写作复数。$i$ 点的合场为
$H=c h+a_i(z_{u_i}+z_{v_i})$，其中 $z_u=X_u+\mathrm iY_u$。插入 $(T_i+\mathrm i Z_i)^q$ 后的单角积分是
$$
        R_i^q I_q(R_i|H|)(H/|H|)^q .
$$
其关于 $x_i$ 的导数为 $H$ 乘次数 $q-1$ 的同一积分，$q\ge1$，直接由 Bessel 级数得出。取 $q=1$，或另乘第 $j$ 点的复自旋。若 $i=j$ 则取 $q=2$，所以同点也没有额外系数。取实部及指数先验的导数便得 (3)。

令 $w_i=\partial_i\psi$，$\psi$ 在闭正象限光滑且紧支。置
$$
 \begin{aligned}
         q(w)&=c h\sum_{i\in I}w_i,\qquad
         g_i(w)=\partial_i w_i-w_i\quad(i\in I),\\
         g_k(w)&=\sum_{i:\,k\in\{u_i,v_i\}}a_i w_i
                                            \quad(k\text{ 为原顶点}),\\
         \mathcal L\psi&=-q(w)-m^{\mathsf T}g(w)
                      =-p^{-1}\sum_{i\in I}\partial_i(p m_i w_i).
 \end{aligned}
$$
$pm_i,pM_{ij}$ 在 $x_i=0$ 均为零。记期望为 $\mathbb E$，由 (3) 对任意光滑试验向量场 $w$ 有
$$
 \begin{aligned}
   \mathbb E A(-q-m^{\mathsf T}g)
             &=\mathbb E\sum_i m_i w_i\partial_i A,\\
   \mathbb E A(-m_j q-(Mg)_j)
             &=\mathbb E\sum_i M_{ij} w_i\partial_i A .
 \end{aligned}                                                       \tag{4}
$$
取梯度场，有精确平方
$$
 \begin{aligned}
     \mathbb E(\mathcal L\psi)^2
        &=\mathbb E\left[
              \sum_{i,j\in I} M_{ij}(\partial_i\partial_j\psi)^2+
                                           g^{\mathsf T}Dg\right]\\
        &\ge c_2\mathbb E\sum_{i\in I}M_{ii}
                 \left[(\partial_i w_i)^2+
                           \mathbf1_{\{1\le x_i\le2\}}w_i^2\right] .
 \end{aligned}                                                       \tag{5}
$$
确实将左侧被积函数写成 $-q\mathcal L\psi-\sum_j g_j(-m_j q-(Mg)_j)+g^{\mathsf T}Dg$。前两项用 (4)，出现 $\partial_i q=q(\partial_i w)$、$\partial_i g=g(\partial_i w)$。再用 (4) 第二式，测试为 $w_i$，向量场为 $\partial_i w$，得所示 Hessian 项。不等式用 (2) 及 $w_i=\partial_i w_i-g_i$。

$\mathcal L$ 的像在 $L^2(p)$ 零均值空间中稠密。给出处理两个端点的方法。在每个位置引入平面坐标 $y_i$，改写 $x_i=|y_i|^2/2$。把 $p$ 作为径向 Lebesgue 密度提升，略去常数。算子正是
$$
       -p^{-1}\sum_i\operatorname{div}_{y_i}
                 (p\,d_i\nabla_{y_i}),\qquad d_i=m_i/(2x_i)
$$
限制到逐点径向函数。由 (3) 及角积分级数，$d_i$ 在每个紧集上光滑严格正，包括 $x_i=0$，这里固定图及正场。且 $d_i$ 一致有界，由单角公式 $I_1(t)/I_0(t)\le t/2$ 和 $|H|\le C$ 即知。若 $B\in L^2(p)$ 垂直于像，提升后对任意紧支测试均为弱解，因为可先对测试在各平面独立转角平均，所得径向函数是 $x$ 的光滑函数。局部椭圆正则性给 $B$ 光滑。用 $B\chi^2$ 试验，$\chi$ 在半径 $R$ 的球为一，$2R$ 外为零，梯度至多 $C/R$，得
$$
       \int\chi^2\sum_i d_i|\nabla_{y_i}B|^2 p
                    \le C R^{-2}\int B^2 p .
$$
故 $B$ 为常数。

## 三　一维积分

固定 $i$ 及全部其它 $x$，简记 $x=x_i$。先去掉新增点 $i$ 和它的两条边，以 $\langle\cdot\rangle_-$ 记余角系统均值。记
$$
       b_*=\langle H\rangle_-,\qquad d_*=\langle H^2\rangle_- .
$$
它们都是非负实数。由非负角展开、$ch$ 这一项和[单点谐波下界 (2)](../../embedding/charge-axis.md#整数电荷的二次幂下界)，
$$
           d_*\ge ch b_*,\qquad d_*\ge c_3 b_*^4 .                   \tag{6}
$$
第二式只须对三个求和项中均值最大的那项保留其平方。两个端点的系数 $a_i$ 一致有界，常数项 $ch\le1$。

记 $p_i$ 为 $x$ 的条件密度。其归一化常数为 $\langle e^{|H|^2/2}\rangle_-$，介于一和固定常数之间。由同点二次谐波级数所有项非负，保留首项得
$$
  p_i(x)M_{ii}(x)\ge c_4 e^{-x} x^2 d_*,
  \qquad
  0\le p_i(x)m_i(x)\le C e^{-x+C\sqrt{x}} x b_* .                   \tag{7}
$$
上界说明如下。一次谐波积分为 $x H\,[2I_1(R_i|H|)/(R_i|H|)]$。取实部，$H$ 中的常数项贡献至多 $C ch e^{C\sqrt x}$（尚未计 $x$）。余项中先把括号内 $H$ 的常数项 $ch$ 也设为零，得到对 $X$ 轴分量同时反号为奇的函数，作为两个端点自旋的函数，其单点弦长 Lipschitz 常数至多 $C a_i e^{C\sqrt x}$。再把 $ch$ 放回，整个函数之差至多 $C ch e^{C\sqrt x}$。这两项估计可对括号的整级数在 $|H|\le C$ 上求一阶导，一次多项式因子吸收入指数。对奇函数用[反射耦合 (1)](../../continuity/mirror.md#单次翻转)，得其期望至多为 $C a_i e^{C\sqrt x}\langle X_{u_i}+X_{v_i}\rangle_-$，得到 (7)。

对单变量函数 $w$，记
$$
          A(w)=\int_0^\infty e^{-x}x^2
                       (|w'|^2+\mathbf1_{[1,2]}w^2)\,dx .
$$
在 $[1,2]$ 内取 $y$ 使 $|w(y)|\le C\sqrt{A(w)}$，将导数从 $y$ 积到 $x$，Cauchy 给
$$
         |w(x)|\le C\sqrt{A(w)}
                     (1+x^{-1/2}+e^{x/2}) .
$$
故由 (7) 及 (6)，
$$
 \begin{aligned}
    \left|\int p_i m_i w_i\,dx\right|^2
       &\le C b_*^2 A(w_i)\\
       &\le C h^{-2/3}
                \int p_i M_{ii}\big[(\partial_i w_i)^2+
                                   \mathbf1_{[1,2]}w_i^2\big]\,dx .
 \end{aligned}                                                       \tag{8}
$$
这里 $b_*^2/d_*\le C\min(b_*/h,b_*^{-2})\le C h^{-2/3}$。无需假设给定其它长度后的磁化一致离零。

## 四　回到原来的边

将 (4) 首式用于 $A=\sum_{i\in I} b_i x_i$，按 (8) 先逐点积分，再用 Cauchy 和 (5)，有
$$
              |\mathbb E A\mathcal L\psi|
                    \le C h^{-1/3}\|b\|_2\|\mathcal L\psi\|_2 .
$$
由像稠密性，$\operatorname{Var} A\le C h^{-2/3}\|b\|_2^2$。最后给定所有原自旋，
$$
     \mathbb E[x_i\mid s]
       =1+a_i^2(1+C_{u_iv_i})+
           a_i c h(X_{u_i}+X_{v_i})+(c h)^2/2 .
$$
条件均值的方差不超过原方差。在原图上，纵向协方差由横向二点支配，后者非负且行和为 $m_i/h\le 1/h$，故最后的线性自旋项加权求和的方差至多为 $C h\|b\|_2^2$。将各权除以 $a_i^2$ 就得到匹配上的 (1)。将任意边集按贪心着色分成有界数个匹配，按二阶范数三角不等式即得全图结论。
