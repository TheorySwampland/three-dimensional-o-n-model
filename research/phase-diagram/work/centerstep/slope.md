# 有序偏移表上的角配分斜率及相对熵

**研究推导，待复核。** 取[分离代价的保序计划 (3)](order.md#同一计划的矩)的图及 $x\ge y$。记 $d_i=r_i^2$，$\delta_i=x_i-y_i$。在这张表上，只看第一张平面的条件圆周图。设
$$
    F(x)=\log Z_{\rm XY}(x),\qquad
    F_t(x)=\log Z_{\rm XY}(x,t),\qquad a_t(x)=F_t(x)-F(x)
$$
依次为普通、加时间偏移 $t$ 的对数配分及增量。各边键强为 $\beta\sqrt{x_i x_j}$。以下用 $\mathbb E_\circ$ 表期望后再对点取平均，若读数为全表量则用 $\mathbb E$ 表示期望。所有指数均允许固定任意小的损失 $\epsilon>0$，上界写在送周期趋于无穷后的上极限中。置
$$
          \alpha=124/321,\qquad \xi=2225/4162,\qquad
                 b_*=(\xi+3\alpha)/4>0.423 .
$$

## 结论

存在 $0\le g_i\le\partial_i a_t(x)$ 使 $\limsup_V\mathbb E_\circ x_i(\partial_i a_t(x)-g_i)\le C t^2$。下列式子的 $\partial_i$ 为对**平方半径**的导数。体积为 $V$，记 $\mathcal C_x,\mathcal C_y$ 为相应普通圆周图的守恒箭头计数律。
$$
 \boxed{\begin{aligned}
  \limsup_V\mathbb E_\circ
    \left[ |\partial_i F(x)-\partial_i F(y)|^{4/3}
                    +|g_i|^{4/3} \right]
                 &\le C_\epsilon t^{\alpha-\epsilon},\\
  \limsup_V\mathbb E_\circ\delta_i
     \left[ |\partial_i F(x)-\partial_i F(y)|
                   +\partial_i a_t(x)\right]
                 &\le C_\epsilon t^{b_*-\epsilon},\\
   \limsup_V V^{-1}\mathbb E\big[
       D(\mathcal C_x\Vert\mathcal C_y)
                    +D(\mathcal C_y\Vert\mathcal C_x)\big]
                 &\le C_\epsilon t^{b_*-\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
因此从 $x$ 到 $y$ 的普通箭头计数的双向相对熵，已比[仅用一次距离](../center/exchange.md#角配分的交换)时允许的幂大，且严格超过 $2/5$。第二行涉及的是在 $x$ 上按其真实偏移 $t$ 计算的角增压导数。若将该处读数换为放大后的偏移 $u\gg t$，下文的条件概率比较不能原样用于这份 $x$ 的律。

## 访问数和小半径

在有偏移的真实周期图上作[无色配对圈展开](../center/loop.md#分量次数与配对图)。$n_i$ 表示逐圈计重数的到访次数之和。给定无色圈，每圈独立选色。每个二维块权二，但第一平面 $P$ 的权为 $2\cosh(t w_C)$，其中 $w_C$ 为按任一定向计算的时间边有符号和，一维余块若有则权一。这由该文的两方向逐圈求和得出，也可见[带偏移的圈权](../center/winding.md#绕圈的总长度)。给定全部分色后，各点平方半径是独立的 Dirichlet 记录，参数是先验参数加各色到访数。

取 $k=\lceil C_0\log(2/t)\rceil$，$C_0$ 为足够大的固定常数，则
$$
                  \mathbb E_\circ n_i\mathbf1_{\{n_i>k\}}
                                   \le C t^2.                        \tag{2}
$$
事实上，有方向的配对圈律相对无偏移时的熵不超过 $C Vt^2$，因为对总时间净流的对数矩母函数在 $[0,2t]$ 介于零与 $CVt^2$，对偏移后角积分取绝对值即可，凸性控制 $t$ 处导数。记零偏移期望为 $\mathbb E_0$。任一子集 $B$ 有
$$
               \mathbb E_0 \exp(2\sum_{i\in B}n_i)\le e^{C|B|},
$$
因为只给端点在 $B$ 的边每端乘一个 $e$，由实角作用有界估计。展开 $\prod_i(1+e^{2n_i-k})$，得 $\log\mathbb E_0\exp(\sum_i n_i\mathbf1_{\{n_i>k\}})\le C V e^{-k}$，故 (2) 由熵变分成立。下文 $k$ 的任意固定幂可以由 $t^{-\epsilon}$ 吸收。

在 $\lambda_P$ 的配对图上，先给定哪些圈使用 $P,Q$ 中任一色，最后才在这两色之间独立选取。每一圈取 $P$ 的概率都不小于一半。因此可将取 $P$ 的圈集与另一份取 $Q$ 的圈集保序耦合。给定这些圈、未分开的资料及 $n_i$，点 $i$ 两份中使用四轴的次数 $m_i$ 相同，使用指定平面的次数为 $l\ge l'$。两份 $d_i$ 的条件律相同，且可先取成同一数，分割比例 $x_i/d_i,y_i/d_i$ 分别有
$$
         \operatorname{Beta}(1+l,1+m_i-l),\qquad
         \operatorname{Beta}(1+l',1+m_i-l')
$$
的律，前者随机支配后者。这里只需计算两份边缘的期望差。特别地，无论用何种保持资料的计划，平均差恰为
$$
                \mathbb E_\circ\delta_i
                    =\mathbb E_\circ\frac{l-l'}{N/2+n_i}.
$$

对[保序计划](order.md#同一计划的矩)，得到
$$
  \begin{aligned}
       \limsup_V\mathbb E_\circ\delta_i x_i^{-3/2}
                     &\le C_\epsilon t^{\alpha-\epsilon},\\
       \limsup_V\mathbb E_\circ
                   \delta_i d_i^{-7/3}\mathbf1_{\{d_i\ge t\}}
                     &\le C_\epsilon t^{\alpha-\epsilon},\\
       \mathbb E_\circ\mathbf1_{\{d_i<t\}}&\le C t^2,\qquad
       \mathbb E_\circ |\log y_i|^p\le C_p
                         \quad(1\le p<\infty).
  \end{aligned}                                                       \tag{3}
$$
第一式用 $\delta_i x_i^{-3/2}\le 2(y_i^{-1/2}-x_i^{-1/2})$。计算右侧均值时可用刚才的分色耦合，$n_i\le k$ 时，两份条件矩差在 $l=l'$ 时为零，其余至多 $C\sqrt{1+k}$，因为单平面平方半径的参数至少一，总参数为 $N/2+n_i$。故付 $C(1+k)^{3/2}\mathbb E_\circ\delta_i$。$n_i>k$ 时付 $C\sqrt{1+n_i}$ 的平均，由 (2) 即足够。对第二式仍用期望差，$d_i$ 的首参数至少二，所以 $n_i\le k$ 时 $\mathbb E[d_i^{-4/3}\mid\text{分色}]\le C(1+k)^{4/3}$，仍只付 $C(1+k)^C\mathbb E_\circ\delta_i$。$n_i>k$ 时直接用 $t^{-4/3}$ 乘该概率。小 $d_i$ 的估计在 $n_i\le k$ 上可先得 $C t^2(1+k)^2$；为去掉对数，将 (2) 中的门槛改成任意 $j\le k$ 仍有 $C(t^2+e^{-j})$，故 $\mathbb E_\circ[n_i^2\mathbf1_{\{n_i\le k\}}]\le C$。末式只需 $|\log y_i|^p\le C_p y_i^{-1/2}$ 及同一负矩界。上述 Beta 负矩估计也可直接以总参数 $b$ 的 $\operatorname{Beta}(1,b-1)$、$\operatorname{Beta}(2,b-2)$ 积分作上界。

## 条件均值间隙

给定四轴外资料后，基准密度正比于 $e^{G(x)}$，$G(x)=F(x)+F(d-x)$。固定其余点为 $z$，用 $m_i(z)$ 表示基准下 $x_i$ 的条件期望，用 $m_i^P(z),m_i^Q(z)$ 表示加上相应真实偏移之后的期望。由[基准格条件及倾斜方向](../center/exchange.md#两个不同平面的倾斜)，
$$
        m_i^P(x_{\ne i})\ge m_i(x_{\ne i})
           \ge m_i(y_{\ne i})\ge m_i^Q(y_{\ne i}) .
$$
注意，即使给定两份耦合的其余点会改变单点律，最外两项之差乘任何只读 $d_i$ 的权再取期望，仍恰好给出同权的 $\delta_i$。

用 $v=x_i/d_i\in[0,1]$。基准单点密度有统一正上下界。对后两份实际所需的单点密度比，记
$$
 R(v)=\frac{d\mu_{i,x_{\ne i}}}{d\mu_{i,y_{\ne i}}}(v)
        \quad\text{或}\quad
 R(v)=\frac{d\lambda_{P,i,x_{\ne i}}}{d\mu_{i,x_{\ne i}}}(v).
$$
其中 $\mu$ 为基准，两种比都不减，以 $\rho(v)$ 记分母的密度。令 $\Delta_i$ 为相应分子与分母的条件均值之差除以 $d_i$。则
$$
        \Delta_i=\operatorname{Cov}_\rho(v,R)
              \ge c\int_0^1 v(1-v)R'(v)\,dv .                       \tag{4}
$$
取两份独立样本作协方差的差分，代入 $R(w)-R(z)=\int_z^w R'(v)\,dv$，用密度下界即可。

### 单点密度的多项式估计

在第一种比中，两份圆周均无偏移，$R$ 本身有共同正上下界。作为 $v$ 的函数，删去点 $i$ 后每一张普通圆周角配分除以删点值，是
$$
             D(v)=\sum_{l\ge0} c_l v^l,\qquad
        c_0=1,\quad 0\le c_l\le C^l/(l!)^2
$$
或将 $v$ 换为 $1-v$ 的式子。事实上只需看单点角积分，合场一致有界。第一种比的分子、分母都是两个此类级数的乘积再乘有界正系数。在第二种比中，分母是第一张普通表的 $D(v)$，分子则是非负系数级数，$l$ 对应有偏移圆周在点 $i$ 使用了 $l$ 枚入箭头。记 $p_l$ 为给定其余点后，偏移律的该次数概率。第二种比可写作
$$
       R(v)=\sum_{l\ge0}p_l\frac{v^l}{D(v) z_l},
          \qquad z_l=\int_0^1 v^l\rho(v)/D(v)\,dv\asymp(l+1)^{-1}.
$$
将 $l>k$ 的和记为 $R_1$，其余记为 $R_0$。第一种比直接取 $R_0=R,R_1=0$。因 $D'/D$ 有上界，$k$ 充分大时有 $R_1'\ge0$，且
$$
       0\le R_1'\le C\sum_{l>k}p_l(l+1)l\,v^{l-1},
          \qquad \int_0^1 R_1'\le C H_i,\qquad
                    H_i=\sum_{l>k}(l+1)p_l .
$$
第一种比取 $H_i=0$。第二种比对 $\lambda_P$ 给定的其余资料取回期望，由 (2) 有 $\mathbb E_\circ H_i\le C t^2$。

两种比均满足
$$
             L_i:=\|R_0'\|_\infty
                   \le C(1+k)^C(\Delta_i+H_i+e^{-k}).               \tag{5}
$$
为证，先从 $R_0$ 减去其在零的值。残余写成一个函数除以分母，分子可用次数不超过 $2k$ 的多项式作二阶一致逼近，误差至多 $C e^{-2k}$，由上述阶乘尾及 $R_0(0)\le C$。分母有界且有正下界，前两阶导数也有界，分子本身的上界至多 $C L_i$。由区间上的多项式 Markov 不等式两次，$\|R_0''\|_\infty\le C(1+k)^4(L_i+e^{-2k})$。若 $L_i>e^{-k}$，则在长度至少 $c(1+k)^{-4}$ 的区间上 $|R_0'|\ge L_i/2$。由于 $|R_0'|\le R'+R_1'$，用 (4) 及 $R_1'$ 的积分上界便得 (5)。

## 斜率的估计

第一种比中，$R'/R$ 是两份基准对数密度沿 $v$ 的斜率差。两个平面的贡献各自非负，故取回第一张平面的标准偏导，得到
$$
     |\partial_i F(x)-\partial_i F(y)|
                \le C\delta_i+C L_i/d_i .
$$
第一项是本点从 $v=y_i/d_i$ 变到 $v=x_i/d_i$，只用 $F$ 的同点二阶导数一致有界，由删点角积分即得。又 $|\partial_i F|\le C$，故在 $d_i<t$ 直接用有界性，其余处由 (5)、(3) 和有权的条件均值间隙得到 (1) 第一行的第一项。

第二种比中，$d_i\partial_i a_t(x)=R'(v)/R(v)$。在 $d_i\ge t$ 上取
$$
          g_i=\frac{(R_0'(v))_+}{d_i R(v)}\le\partial_i a_t(x)
$$
而 $d_i<t$ 上令 $g_i=0$。记 $q=4/3$，在前一部分对 $x_i$ 按 $R\rho$ 作条件平均，得到
$$
 \begin{aligned}
   \mathbb E[g_i^q\mid x_{\ne i},d,\text{外部资料}]
        &\le C d_i^{-q} L_i^{q-1}
                                  \int_0^1 R'(v) R(v)^{1-q}\,dv\\
        &\le C d_i^{-q} L_i^{q-1}(L_i+C H_i)^{2-q}
         \le C d_i^{-q}(L_i+H_i).
 \end{aligned}
$$
用了正部导数不超过 $R'$ 及函数 $a^{2-q}$ 的凹性。以 (5) 代入，$\Delta_i/d_i^q$ 部分按 (3) 第二行计费，$d_i^{-q}H_i$ 的平均至多 $C t^{2-q}$。对所删的导数，$d_i\ge t$ 上只须付 $\int v R_1'(v)\rho(v)\,dv\le C H_i$。在 $d_i<t$ 时，$0\le x_i\partial_i a_t(x)\le x_i\partial_i F_t(x)$，后者恰为给定半径后第一平面的条件到访数。所以在这些点的平均费用至多 $\mathbb E_\circ n_i\mathbf1_{\{d_i<t\}}$。用 (2) 去掉超过 $k$ 的项，其余按 $C t^2\mathbb E_\circ[n_i(1+n_i)^2\mathbf1_{\{n_i\le k\}}]\le C't^2$，末步仍用 (2) 证明中的各档尾界。由此证得 (1) 第一行和所述删项界。第二行对保留项用 Hölder 及[四次费用](order.md#同一计划的矩)即可，删去的部分用 $\delta_i\le x_i$。

## 普通箭头的相对熵

对数半径平方是守恒箭头律的自然参数，充分统计量为入箭头数。因此双向相对熵之和等于
$$
       \sum_i (\log x_i-\log y_i)
                   [x_i\partial_i F(x)-y_i\partial_i F(y)] .
$$
按 $y_i(\log x_i-\log y_i)\le\delta_i$，第一类项用 (1) 第二行即可。其余至多
$$
      C\sum_i\delta_i\log(x_i/y_i)
           \le C'\sum_i (1+|\log y_i|)\delta_i^2/x_i .
$$
当 $y_i\ge x_i/2$ 时由对数的导数，另一半用 $\delta_i\ge x_i/2$。由 (3) 首行和 Hölder，
$$
        \mathbb E_\circ \delta_i^2/x_i
             \le(\mathbb E_\circ\delta_i^4)^{1/3}
                     (\mathbb E_\circ\delta_i x_i^{-3/2})^{2/3}.
$$
可用的幂次为 $(\xi+2\alpha)/3>b_*$。因 $\delta_i^2/x_i\le1$，用 (3) 的对数高矩只损失任意小的幂。这给出 (1) 的末行。
