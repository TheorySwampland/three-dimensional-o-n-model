# 只在初端测量的有符号荷响应与反射配平的损失

**研究推导，待复核。** 允许局部测试带任意实号。固定一张正荷源表，逐点增加负荷源。利用初端的负荷二阶亏损和它对**单个正荷源**的导数，可以估计两端中性响应之差。用在[局部磁化反向下降](reverse.md)的问题时，反射配平确实消掉了首阶大项，但留下的单点导数仍有磁化率量级。

## 初端的两个二次型

有限零场铁磁 $O(N)$ 球面图，$N\ge2$。写 $z=X+\mathrm iY$，对两张非负实表 $p,q$ 定义
$$
   F(p,q)=\log\left\langle
          \exp\sum_j (p_j z_j+q_j\bar z_j)\right\rangle_0 .
$$
固定 $p$，取 $q^0\le q^1$，$\Delta$ 为末端减初端。对任意实列 $v$ 和任意点 $i$，置
$$
    m_i=F_{p_i},\qquad C_i[v]=\partial_{q_v}m_i,\qquad
    D[v]=-\partial_{q_v}^2 F,\qquad
    Q_i[v]=\partial_{p_i}D[v],
$$
其中 $\partial_{q_v}=\sum_j v_j\partial_{q_j}$。则 $\Delta m_i\ge0$，$D[v],Q_i[v]\ge0$，而且
$$
   \boxed{\quad
     |\Delta C_i[v]|\le\Delta m_i\sqrt{D^0[v]}
                           +\sqrt{2\,\Delta m_i\,Q_i^0[v]} .
           \quad}                                                  \tag{1}
$$
两个二次型都只在 $(p,q^0)$ 计算。若 $p_i>0$，有 $p_i Q_i[v]\le2D[v]$。两份测试支撑允许重合。

## 极点表示与比较

先对严格正源作[非负系数两荷多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)。若 $Z(p,q)$ 是其中一份多项式，$n_j$ 足以清去分母，则
$$
        P(q,y)=\left(\prod_j y_j^{n_j}\right)Z(1/y,q)
$$
是实稳定齐次多项式，系数非负。确实 $q$ 取上半平面，$1/y$ 取下半平面，在两组分别乘 $-\mathrm i,\mathrm i$ 后取右半平面，因总荷相同而不改值。下文暂把 $F$ 取成 $\log Z$。

令 $w=(q,1/p)$，$V=(v,0)$。$P$ 对正方向 $w$ 双曲。设
$$
         P(w+tV)/P(w)=\prod_\nu (1+t\lambda_\nu).
$$
全部 $\lambda_\nu$ 为实数，允许有零，并有 $D[v]=\sum_\nu\lambda_\nu^2$。对任一坐标 $a$，存在 $\alpha_{\nu a}\ge0$ 使
$$
        \partial_a\log P(w+tV)
                       =\sum_\nu\frac{\alpha_{\nu a}}{1+t\lambda_\nu}.
                                                                    \tag{2}
$$
在左侧，$\partial_a$ 是在所列点的坐标偏导。确实考察关于 $x$ 的有理函数 $\partial_a\log P(x w+V)$。若 $\operatorname{Im}x>0$，由于各变量均在上半平面，在第 $a$ 坐标再加一变量时没有虚部非负的根。故所列对数导数虚部非正。它只可能在 $-\lambda_\nu$ 有极点，无穷远为零。由实系数及上半平面的虚部符号，各个极点均为简单极点且留数非负。按齐次性换成 $t=1/x$ 即得 (2)，重根时可把留数任意非负分摊。此处用的是[同号荷极点](../../../ising-to-o-n/work/dimer-hit/cubic/charge-pole.md#有限多项式)的实稳定框架。

取 $a=y_i$。因 $m_i=n_i/p_i-p_i^{-2}\partial_{y_i}\log P$，得
$$
 \begin{aligned}
     m_i(p,q+t v)
       &=m_i+t C_i[v]-\frac{t^2}{p_i^2}
                \sum_\nu\frac{\alpha_{\nu,y_i}\lambda_\nu^2}
                                    {1+t\lambda_\nu},\\
     Q_i[v]&=\frac{2}{p_i^2}
                       \sum_\nu\alpha_{\nu,y_i}\lambda_\nu^2 .
 \end{aligned}                                                      \tag{3}
$$
又 $\sum_a w_a\alpha_{\nu a}=1$ 可对各不同根按重数平均后成立，因
$\sum_a w_a\partial_a\log P(xw+V)=\partial_x\log P(xw+V)$。于是 $p_i Q_i[v]\le2D[v]$。改取 $a=q_j$，对 $t$ 作两次微分得到
$\partial_{q_j} D[v]=-2\sum_\nu\alpha_{\nu,q_j}\lambda_\nu^2\le0$。

特别地，$|t|\sqrt{D^0[v]}<1$ 时，$q$ 沿两端间的直线移动，$P(q+t v,1/p)$ 始终不为零。即使某个 $q_j+t v_j$ 已是负数，这段仍有
$$
    \partial_{q_j} m_i
             =-p_i^{-2}\partial_{q_j}\partial_{y_i}\log P\ge0
$$
的实点比较。用到的是[实稳定多项式的 Rayleigh 不等式](../disorder/stable.md)，在任意实的非零点都适用。也可由二元实特化证明，固定其余变量后，让 $q_j$ 在上半平面，$\partial_{y_i}\log P$ 在实 $y_i$ 处虚部非正，再从实 $q_j$ 沿虚方向微分即可。沿 $q$ 积分并在两端代入 (3)，末端非正的余项可舍，得到
$$
       0\le \Delta m_i+t\,\Delta C_i[v]
                         +\frac{t^2 Q_i^0[v]}
                                  {2(1-|t|\sqrt{D^0[v]})}.
$$
取 $t$ 与 $\Delta C_i[v]$ 反号，
$|t|^{-1}=\sqrt{D^0[v]}+\sqrt{Q_i^0[v]/(2\Delta m_i)}$，即得 (1)。零分母或退化值由优化时加小正数送极限处理。用紧收敛传全部所需的导数，最后令非负表上的补小正数趋零。

## 初端只开一类荷

以下取真实球面图，$p=u\mathbf1$，$q^0=0$，$q^1=u\mathbf1$，$u=h/2>0$。记
$$
      S=\sum_k s_k,\qquad V=\sum_k v_k s_k,\qquad
        c_{aw}=\frac2N\langle s_a\cdot s_w\rangle_0,
$$
下标 $a,w$ 也可直接写线性组合 $S,V$。则 $m_i^0=0$，$m_i^1=\langle X_i\rangle_h$，而
$$
 \begin{aligned}
    C_i^0[v]&=c_{iV},\\
    C_i^1[v]&=\sum_j v_j\big(\langle Y_iY_j\rangle_h+
                                   \operatorname{Cov}_h(X_i,X_j)\big),\\
    D^0[v]&=u^2\left(c_{SV}^2-
                  \tfrac12\langle z_S^2\bar z_V^2\rangle_0\right),\\
    Q_i^0[v]&=u\left(2 c_{SV}c_{iV}-
                         \langle z_i z_S\bar z_V^2\rangle_0\right).
 \end{aligned}                                                      \tag{4}
$$
这里只须在零场展开并使用同号总次数相同，$z_S,z_V$ 用相同的线性组合。由正交不变性，对任意两份线性组合 $A,B$，
$$
   \langle z_A z_B\bar z_V^2\rangle_0
     =\frac8{(N-1)(N+2)}
       \left\langle (A\cdot V)(B\cdot V)
                    -\frac1N(A\cdot B)|V|^2\right\rangle_0.         \tag{5}
$$
确实将内空间共同随机旋转后，给定 $V$，左边对 $A,B$ 的双线性型绕 $V$ 不变，且在 $A,B$ 上取迹为零，因为复方向与自身的双线性点积为零。取 $A=B=V$ 时的球面四次矩为 $8|V|^4/[N(N+2)]$，由此确定系数。

## 对称点的差

取不同的 $i,j$，假设图有交换二点的保权自同构。置 $v=e_i-e_j$，有 $c_{SV}=0$。按 (4)、(5) 及
$(s_i+s_j)\cdot(s_i-s_j)=0$，
$$
   \boxed{\qquad
       Q_i^0[v]=
        \frac{4u}{N(N-1)(N+2)}
               \langle (s_i+s_j)\cdot S\, |s_i-s_j|^2\rangle_0
           \asymp u c_{iS} .
            \qquad}                                                 \tag{6}
$$
可比常数只需 $N$ 及两点的总邻接强度上界。为证可比性，固定两自旋为 $a,b$，记 $t=a\cdot b$。对 $k\ne i,j$，余图的条件均值可写为
$$
      \mathbb E[s_k\mid a,b]=A_k(a,b)a+B_k(a,b)b ,
$$
其中 $A_k,B_k\ge0$，各自在任意两组 $a,b$ 下相差固定倍以内。确实用[标记路与配分比](../sign/bridge.md#条件于中间点)，从 $k$ 的标记腿分别接到来自 $i,j$ 的场腿。每条路的余项是削弱后的正配分与原配分之比，改变两点方向时这两个配分各自只付总邻接强度决定的常数。于是
$$
   \mathbb E[(a+b)\cdot S\mid a,b]
                   =(1+t)\big(2+\sum_{k\ne i,j}(A_k+B_k)\big).
$$
括号在全部 $a,b$ 上一致可比。两点联合密度和两份球面先验的乘积也一致可比。故再乘 $|a-b|^2=2(1-t)$ 前后的均值可比，而乘前的均值为 $N c_{iS}$，得到 (6)。

所以用对称点配平虽然消去 (4) 中的线性组合 $c_{SV}$，却没有减小 (1) 的第二项所用的根导数。此处的结论只针对该上界本身，不排除其它做法保留两个源端的余项相消。
