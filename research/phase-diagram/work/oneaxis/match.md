# 同一首阶球谐的局部换权

**研究推导，待复核。** 有限铁磁球面图，$N\ge2$。固定正交轴 $Y,X$，记 $z_i=Y_i+\mathrm i X_i$。在普通作用以外，允许任意非负场 $h_iY_i$ 及任意有限多个仿射因子 $1+t_aY_{i(a)}$，$0\le t_a<1$。记
$$
         m_i=\langle Y_i\rangle,\qquad T_{ij}=\langle X_iX_j\rangle,
                  \qquad P_{ij}=\operatorname{Cov}(Y_i,Y_j).
$$
则对任意 $x,j$ 及整数 $k\ge1$，
$$
 \boxed{\quad
     0\le\langle z_j^k\rangle\le m_j^k,\qquad
   |\operatorname{Cov}(Y_x,z_j^k)|\le k T_{xj} m_j^{k-1}.
        \quad}                                                       \tag{1}
$$
容许 $x=j$，约定 $0^0=1$。这些均值与协方差是实数。

令 $\omega_N$ 为均匀单位球面上一根坐标的分布。只要求 $m_j\le m_0<1$，常数可依赖 $N,m_0$。若 $G$ 是 $[-1,1]$ 上的有界可测函数，且 $\int tG(t)\,d\omega_N(t)=0$，则
$$
 \boxed{\begin{aligned}
       |\operatorname{Cov}(Y_x,G(Y_j))|
                    &\le C \|G\|_\infty m_j T_{xj},\\
       |\langle G(Y_j)\rangle-\omega_N G|
                    &\le C \|G\|_\infty m_j^2 .
 \end{aligned}}                                                     \tag{2}
$$
若 $j$ 本身没有额外场或标记，$m_0$ 只需依赖该点普通边强之和的上界和 $N$。这是因为给定邻居后的单球磁化模长有统一小于一的上界。

## 一类荷源的极点

置
$$
 F(w)=\langle e^{w z_j}\rangle,\quad
 B_+(w)=\frac{\langle z_x e^{w z_j}\rangle}{F(w)},\quad
 B_-(w)=\frac{\langle\bar z_x e^{w z_j}\rangle}{F(w)} .
$$
$F$ 为实整函数且系数非负，因固定 $X,Y$ 以外的投影后，普通边及同向源在圆周上的 Fourier 系数都非负。$F(0)=1$。在上半平面 $F$ 无零点，且
$$
    \operatorname{Im}(F'/F)\le0,\qquad
    \operatorname{Im}B_+\le0,\qquad \operatorname{Im}(-B_-)\le0 .
$$
为此在 $w z_j$ 以外，分别加 $a z_x$ 或 $-a\bar z_x$。$w,a$ 在上半平面时，两者各自给出[球面锥源](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)的同向闭锥速度。具体地令时间源为 $-\mathrm i y_0 X$，空间源为 $y_1Y$；两种新增项的 $(y_0,y_1)$ 分别为 $(-a,a)$ 和 $(-a,-a)$，用实系数共轭后的负管。仿射因子按[余轴的仿射因子](../../../ising-to-o-n/work/continuity/charge-face.md#余轴的仿射因子)保留同一个锥。因而所得配分有实稳定多项式的紧一致逼近，闭锥方向可先取内点再传极限。对 $a$ 的一元多项式根均不在上半平面，在 $a=0$ 取对数导数得所需符号。$F'/F$ 的情形同理。

由此 $F$ 的根全为负实数，记作 $-1/b_\nu$，$b_\nu>0$，按重数列出。有
$$
 \begin{aligned}
  & F(w)=e^{a w}\prod_\nu(1+b_\nu w),
           \qquad a\ge0,\qquad a+\sum_\nu b_\nu=m_j ,\\
  & B_\pm(w)-B_\pm(0)
          =\mp w\sum_{\nu\ge0}\frac{\rho_{\nu,\pm}}{1+b_\nu w},
       \qquad b_0=0,\quad \rho_{\nu,\pm}\ge0,\quad
                     \sum_{\nu\ge0}\rho_{\nu,\pm}=T_{xj}\mp P_{xj}.
 \end{aligned}                                                      \tag{3}
$$
若有重根，把一组的留数任意非负分摊到同值指标即可。

以下给出传极限的细节。任一实有理函数 $R$ 在上半平面虚部非正，且在零点附近解析时，有
$$
     R(w)-R(0)=-w\sum_\nu\frac{\rho_\nu}{1+b_\nu w},
                    \qquad \rho_\nu\ge0,\quad \sum\rho_\nu=-R'(0).
$$
事实上每个极点必为实简单极点，留数非负，多项式部分至多为一次且斜率非正，可计入 $b=0$。在上述逼近上取 $R=F'/F,B_+,-B_-$。这里每个非零 $b$ 都对应逼近的 $F$ 的一个根。零点附近一致无根，故所有 $b$ 一致有界，有限测度的总量收敛。除 $b=0$ 外，极限只可能支在实际根参数上。按小圆积分读每组留数，便得 (3) 第二行，其总量直接在零点求导。

对 $F'/F$，每个非零 $b$ 按重数给 $\rho=b^2$。于是在 $w>0$ 上
$$
          0\le F'(w)/F(w)
              = m_j-\rho_0 w-\sum_\nu\frac{b_\nu^2 w}{1+b_\nu w}.
$$
左侧用非负系数。令 $w\to\infty$，得 $\rho_0=0$ 且 $\sum b_\nu\le m_j$。积分并用 $F(0)=1$ 得第一行。上述极限公式也可先在原点的小圆盘内得出，再按解析延拓用于整个正实轴。

## 读出各阶系数

$F$ 的每阶系数非负且不超过 $e^{m_j w}$ 的相应系数，因 $1+bw$ 逐系数被 $e^{bw}$ 控制。对每个出现的 $b_\nu$，$F(w)/(1+b_\nu w)$ 也有同一性质，包括 $b_0=0$。故 (3) 乘回 $F$，读第 $k$ 次项得
$$
 \begin{aligned}
      0\le-\operatorname{Cov}(z_x,z_j^k)
                   &\le k(T_{xj}-P_{xj})m_j^{k-1},\\
      0\le\operatorname{Cov}(\bar z_x,z_j^k)
                   &\le k(T_{xj}+P_{xj})m_j^{k-1}.
 \end{aligned}
$$
两项平均，使用 $|P_{xj}|\le T_{xj}$ 即是 (1)。

把 $z_j^k$ 绕 $Y$ 轴平均，得归一化带状球谐 $P_k(Y_j)$，$P_k(1)=1$。这是齐次调和多项式的稳定子平均，见[整数电荷的球谐读法](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)。$N=2$ 时取关于实轴的反射平均。由球谐正交与加法公式，$\int P_k^2\,d\omega_N=1/d_k$，其中 $d_k$ 是 $k$ 次球谐空间维数，$d_k\le C_N(1+k)^{N-2}$；又 $|P_k|\le1$。两份读数均保留这一平均，因为模型绕 $Y$ 不变。故在 $G=\sum_k c_k P_k$ 的 $L^2(\omega_N)$ 展开中，$c_1=0$，且 $|c_k|\le d_k\|G\|_\infty$。每张有限图上 $Y_j$ 边缘的密度有界，故可以在两个读数中传 $L^2$ 极限。对 $k\ge2$ 用 (1) 求和，按 $m_j\le m_0$ 一致收敛，即得 (2)。

## 从仿射标记到指数场

在 $j$ 暂无额外场与标记的图上，固定 $0\le b\le b_0<1$。令 $f(H)=\omega_N(t e^{Ht})/\omega_N(e^{Ht})$，取唯一非负 $H$ 满足 $f(H)=b/N$。对 $0\le v\le1$ 定义
$$
 \begin{aligned}
       r(v)&=\frac{\omega_N(t^2 e^{v H t})}{\omega_N(e^{v H t})},
       &\alpha(v)&=\frac{f(H)-f(vH)}{r(v)-f(H)f(vH)},\\
       W_v(t)&=\frac{e^{v H t}(1+\alpha(v)t)}
                      {\omega_N(e^{v H t}(1+\alpha(v)t))}.
 \end{aligned}
$$
因 $r(v)\ge1/N$，有 $0\le\alpha(v)\le b$。前者是按 $|t|$ 以 $\cosh(vH|t|)$ 递增重权。分母一致正。于是 $W_0=1+b t,\ W_1=e^{H t}/\omega_N(e^{H t})$，全程 $\omega_N W_v=1,\ \omega_N(tW_v)=b/N$。由 $H=b+O(b^3)$，$\alpha(v)=(1-v)b+O(b^3)$，余项对 $v$ 的一阶导数同阶，有 $\|\partial_vW_v\|_\infty\le C b^2$。

以 $m_x(v)$ 表乘 $W_v(Y_j)$ 后的根磁化，则
$$
       \boxed{\qquad
           |m'_x(v)|\le C b^2 m_j T_{xj},\qquad
           |m_x(1)-m_x(0)|\le C b^2 m_j T_{xj}.
             \qquad}                                                \tag{4}
$$
右侧全在撤去本枚标记的图上读出。事实上先加 $vH$ 再乘仿射因子，每步由纵向协方差支配和有界重权知 $|m_x(v)-m_x|\le C b T_{xj}$。而
$$
      m'_x(v)=
       \frac{\operatorname{Cov}(Y_x,\partial_v W_v(Y_j))
                 -(m_x(v)-m_x)\langle\partial_v W_v(Y_j)\rangle}
            {\langle W_v(Y_j)\rangle}.
$$
两处期望及协方差均在撤标记的图上。代入 (2) 给出第一式，积分给第二式。特别可让其它各处也正处于仿射与指数的这种混合权上。

## 首阶球谐直至硬钉

(1) 还允许把有界函数改成概率测度，包含把 $s_j$ 钉成 $+Y$。在 $j$ 无额外场与标记时记
$$
         m_x^{[t]}=\langle Y_x\rangle_{H(t)Y_j},\qquad
                f(H(t))=t,\quad 0\le t<1.
$$
$t=1$ 表示钉正。则
$$
          \boxed{\quad
       |m_x^{[t]}-m_x-Nt P_{xj}|\le C t^2 m_j T_{xj}.
                 \quad}                                            \tag{5}
$$
常数只读 $N$ 与 $j$ 的总入射强度上界。

事实上令 $W_t(y)=e^{H(t)y}/\omega_N(e^{H(t)y})$，$t=1$ 时把 $W_t\,d\omega_N$ 直接取为点质量。其前两阶系数是 $1,Nt$。对全部 $k\ge2$，其系数绝对值至多 $C d_k t^2$。当 $t\ge1/2$ 时用 $|P_k|\le1$，当 $t<1/2$ 时用 $W_t(y)=1+Nty+O(t^2)$。在原图上 $\langle W_t(Y_j)\rangle$ 因有限能量有一致正上下界，并且
$$
  \langle W_t(Y_j)\rangle=1+Nt m_j+O(t^2m_j^2),\qquad
  \operatorname{Cov}(Y_x,W_t(Y_j))=Nt P_{xj}+O(t^2m_jT_{xj})
$$
由 (1) 如 (2) 求和而得。相除即得 (5)。当 $t\uparrow1$，有界连续的有限图积分传到固定自旋值，故不需要给点质量使用 $L^2$ 展开。
