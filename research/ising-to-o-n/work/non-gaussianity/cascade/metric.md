# 以旋转核的行和作扩散系数的平方分解

**研究推导，待复核。** 对[磁极点上失去方差界的测试](../plateau/hopf.md#三维磁极点)，可把要估计的二阶项写成每对点的一份完全平方和一份带号的空间图能量。完全平方里只出现振幅律和旋转核行和的对数导数。保留非局部项以后，对所有线性函数有严格的正性比较。以下未证明非线性函数所需的一致常数。

## 旋转核及行和

任意有限零场铁磁单位球面图，$N\ge2$，取非空正交分块 $A,B$，维数 $d,e$，$d+e=N,\ \lambda=d/N$。写 $r_i=|s_i^A|^2$，选严格正的确定窗 $h_i$，改用变量 $x_i=h_i r_i$。记开盒 $\prod_i(0,h_i)$ 上 $x$ 的概率密度为 $\mu$，对数为 $V$，给定 $x$ 后的平均用帽号。令
$$
 \begin{aligned}
     K_{ij}&=\frac2N h_i h_j
            \widehat{s_i^A\cdot s_j^A}\,
            \widehat{s_i^B\cdot s_j^B},&
     m_i&=\sum_j K_{ij},\\
       H&=\sum_i(x_i-\lambda h_i),&
     L f&=-\mu^{-1}\sum_i\partial_i(\mu m_i\partial_i f).
 \end{aligned}
$$
给定振幅后两块方向独立。每点对角元 $K_{ii}=2x_i(h_i-x_i)/N$，其余项非负，可按实坐标逐边展开。对光滑函数 $\psi$，
$$
     \mathbb E[(x_i-\lambda h_i)\psi]=
                   \mathbb E\sum_j K_{ij}\partial_j\psi,
                 \qquad LH=H .                                    \tag{1}
$$
在原模型中对 $s_i^a s_i^b \psi$ 作共同旋转分部，$a\in A,\ b\in B$，取 $\dot s^a=s^b,\ \dot s^b=-s^a$，然后对 $a,b$ 求和。前两因子的导数和为 $d(1-r_i)-e r_i$，余项由 $\dot x_j=2h_js_j^a s_j^b$ 给出。得到首式，再对 $i$ 求和即得次式。

$\mu$ 是逐点 Beta 密度乘闭盒上光滑严格正的因子。$m_i/[x_i(h_i-x_i)]$ 同样光滑严格正。后者用对角下界及两点分子中每端半径至少出现二次的展开。特别 $i\ne j$ 时，
$$
       \ell_{ij}=\partial_i\log m_j,\qquad
                c_{ij}=\partial_i\partial_j V
$$
在闭盒上有界。$d,e\le2$ 时 $c_{ij}\ge0$，由[两块格条件](../../os/vector/cluster.md#振幅单调差与正链权)。这些有界性不要求跨图一致。

## 平方分解

记 $p_i=\partial_i f,\ f_{ij}=\partial_i\partial_j f$，$\mathcal E(f)=\mathbb E\sum_i m_i p_i^2$。对闭盒上任一光滑实函数，
$$
 \boxed{\begin{aligned}
  \mathbb E(Lf)^2-\mathcal E(f)
      ={}&\mathbb E\sum_i m_i^2 f_{ii}^2\\
       &+\mathbb E\sum_{i<j}m_i m_j
             \left[
             2\left(f_{ij}+
                \frac{\ell_{ij}-\ell_{ji}}2(p_j-p_i)\right)^2
              +\left(c_{ij}-\frac{\ell_{ij}^2+\ell_{ji}^2}{2}\right)
                        (p_j-p_i)^2
               \right].
 \end{aligned}}                                                     \tag{2}
$$
不要求 $L$ 的半群保序。相较于[常系数可逆热流](../plateau/stein.md#可逆热流给出的另一份正核)，这里改动扩散系数后出现两个交叉对数导数。

具体地，对向量场 $u,v$ 写 $D u=-\mu^{-1}\sum_i\partial_i(\mu m_i u_i)$。两次分部给
$$
 \mathbb E[D u\,D v]
   =\mathbb E\sum_{ij}\left\{
       \partial_j(m_i u_i)\partial_i(m_j v_j)
                       -(\partial_{ij}V)m_i m_j u_i v_j\right\}.
$$
边界处 $\mu m_i$ 在第 $i$ 个方向按正次幂消失。若两次分部的方向相同，仍有 $m_i\partial_i(m_i v_i)=O(m_i)$；方向不同时 $\partial_j(m_i v_i)=O(m_i)$。对角的 $(\partial_{ii}V)m_i^2$ 有界。故各项可先截去端点再取极限。

第一次用 $u=v=p$，第二次用 $u=\mathbf1,\ v_i=p_i^2$。后一次的左侧由 (1) 及 $\partial_i H=1$ 恰为 $\mathcal E(f)$。两式相减，同点项只剩 $m_i^2 f_{ii}^2$。合并 $i,j$ 和 $j,i$，除以 $m_i m_j$ 后为
$$
    2 f_{ij}^2+2(\ell_{ij}-\ell_{ji})(p_j-p_i) f_{ij}
                    +(c_{ij}-\ell_{ij}\ell_{ji})(p_j-p_i)^2 .
$$
配方即得 (2)。

## 非局部的线性下界

若 $p$ 为确定向量，记 $f=\sum p_i(x_i-\lambda h_i)$。此时
$$
 \boxed{\quad
     \sum_{i<j}\mathbb E\left[m_i m_j(c_{ij}-\ell_{ij}\ell_{ji})\right]
                                            (p_i-p_j)^2
       =\mathbb E(Lf-f)^2+
                    \sum_{i<j}\mathbb E K_{ij}\,(p_i-p_j)^2 .
       \quad}                                                       \tag{3}
$$
事实上 (1) 给 $\mathbb E f^2=\mathbb E[p^{\mathsf T}Kp]$。在 (2) 的左侧提出 $\mathbb E(Lf-f)^2$，就只余下 $\mathcal E(f)-\mathbb E f^2$，展开即可。

逐对取符号会丢失 (3)。例如三点路径 $1,2,3$，两边都严格铁磁。在给定振幅的角图中，配分等于两份单边配分的乘积，故 $c_{13}=0$。设 $a=r_1$ 趋零，其余振幅固定于内部。由单边余弦均值在零耦合处导数严格正，两块的端点二点分别等于端点半径之积乘沿路的两个单边余弦均值，故
$$
                  K_{13}=\mathrm{const}\cdot a+O(a^2)
$$
且首项系数严格正。$m_3$ 只有 $K_{13}$ 依赖第一点，故 $\ell_{13}>0$ 在一处开集成立，(2) 中最后的系数在那里为负。取 $r_1,r_3$ 同时充分小，还使 $\ell_{13},\ell_{31}$ 同为正，故配方以前的 $c_{13}-\ell_{13}\ell_{31}$ 也可能为负。

## 分块读数的精确方差界

现在要求 $\mu$ 正关联，例如 $d,e\le2$。把格点任意分割成非空块 $B$，取
$$
       X_B=\sum_{i\in B} x_i,\qquad
                f(x)=\sum_B u_B(X_B)
$$
其中 $u_B$ 为任意连续可微实函数，允许导数变号。取
$$
       D_{BC}(s,t)=\operatorname{Cov}
              (\mathbf1_{\{X_B>s\}},\mathbf1_{\{X_C>t\}})\ge0 .
$$
有
$$
 \boxed{\qquad
     \mathcal E(f)-\operatorname{Var} f
        =\frac12\sum_{B,C}\int_{\mathbb R^2}
               D_{BC}(s,t)\,[u'_B(s)-u'_C(t)]^2\,ds\,dt\ge0 .
        \qquad}                                                     \tag{4}
$$
确实按指标函数积分展开方差，得到混合项 $\sum_{B,C}\int D_{BC}(s,t)u'_B(s)u'_C(t)\,ds\,dt$。核的行和满足
$$
     \sum_C\int D_{BC}(s,t)\,dt
          =\operatorname{Cov}(\mathbf1_{\{X_B>s\}},H).
$$
将它乘 $u'_B(s)^2$ 再积分，就等于 $H$ 与 $(u'_B)^2$ 的原函数在 $X_B$ 处取值的协方差。由 (1) 恰为 $\mathbb E\sum_{i\in B}m_i u'_B(X_B)^2$，证得 (4)。这一部分只需 $\mu$ 正关联和总和 $H$ 的一次分部式。亦可取非负系数 $a_{Bi}$ 使 $\sum_B a_{Bi}=1$，改用 $X_B=\sum_i a_{Bi}x_i$。此时左侧的能量要换成
$$
                \mathbb E\sum_i m_i\sum_B a_{Bi}u'_B(X_B)^2 .
$$
该量可比真实的 $\mathcal E(f)$ 大，差额是每个位置按 $a_{Bi}$ 所取斜率的加权方差乘 $m_i$ 后的和。

特别对 (4) 中的光滑函数，(2) 的右侧总量非负，因为它是 $\mathbb E(Lf-f+\mathbb E f)^2$ 加上 (4) 的差。尚未将 (4) 推广到一般光滑函数或[多层凸恢复](../arrival/rectify.md)所用的复合读数。

## 对牛顿平台的检验

取三维最近邻球面、固定有限 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$、W 及[纯牛顿平台](../plateau/selector.md)。按[磁极点](../arrival/polemode.md)的先后次序取增边图和窗 $h_i=H_i$。窗为零处可在每张固定图上用任意充分小的正数代替，不影响下列极限。令 $c=1-\lambda$，取[凸恢复和斜率](../arrival/gradient.md)，使
$$
           F=\mathcal F(r)-c H,\qquad
             \partial_i F=S_i-c,\qquad
             F=c\lambda |M|^2+o_{L^2}(1).
$$
则 $\operatorname{Var}F\to2N c^2\lambda^2>0$，同时 $\mathcal E(F)\to0$。确实能量按 $K$ 的定义展开，每对跨块实轴 $a,b$ 只须估计
$$
        \mathbb E\left[
         \left(\sum_i h_i(S_i-c)^2 s_i^a s_i^b\right)
         \left(\sum_j h_j s_j^a s_j^b\right)\right].
$$
第一因子有一致二阶界，因为给出全部绝对值后按两色铁磁符号展开二阶矩，系数 $(S_i-c)^2$ 可以用一放大。第二因子可在二阶逼近下换成 $M_aM_b$，换后用跨块斜率的平方误差即可。

在每个固定图上解 $L f=F-\mathbb E F$，可以取闭盒上光滑的解。将算子抬到原球面乘积，对相对独立球面先验的振幅密度因子作负散度，在第 $i$ 点球面方向取系数 $m_i/[4x_i(h_i-x_i)]$，因为 $|\nabla_{s_i}x_i|^2=4x_i(h_i-x_i)$。系数光滑严格正，解紧连通流形的椭圆方程后按各点的 $O(d)\times O(e)$ 平均，得到只读 $x$ 的解。端点处的光滑性同[球面上的值域论证](../replica/hessian.md#两次共同旋转)。

由 Cauchy，
$$
      (\operatorname{Var}F)^2\le\mathcal E(F)\mathcal E(f),
                    \qquad \mathbb E(Lf)^2=\operatorname{Var} F .
$$
故 $\mathcal E(f)\to\infty$，(2) 的右侧除以 $\mathcal E(f)$ 必趋于 $-1$。特别若只用到这批解，能证明右侧至少为 $-(1-\eta)\mathcal E(f)$，$\eta>0$ 一致，就可排除该平台。这一条件无需逐对非负。
