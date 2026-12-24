# 保留一处负二荷的同号比较去掉两项对数

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，取[周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态。用[条件时间](../summable/duration.md)的 $z,V,g_r,b_r$，$c_r=b_r/(\sqrt2\,g_r)$。先送热力学极限。以下只在采用的尺度使用二荷纪录和有限个分离读数，不用 $r g_r$ 的正下界。

## 结论

假定 W，即按方差定标的磁场在各子列极限中四点满足 Wick 分解。设 $r\to\infty$ 是二进半径，在 $r$ 上有牛顿磁核和[可积二荷纪录](../plateau/selector.md)，本页在四荷的结论中取
$$
    b_l\le C_0 (r/l)^\rho b_r\quad(1\le l\le r),\qquad 1<\rho<5/4.
$$
三荷时只须 $1<\rho<3/2$。取 $s/r\to\infty$，外尺度 $s$ 为[宽二荷纪录](../twoplane/regular.md)，$h_s$ 是支在 $s$ 级固定厚壳上的非负光滑窗，$V(0,h_s)=1$，在立方带号坐标置换下不变。设 $I=\{y:\alpha r\le |y|\le\beta r\}$，$0<\alpha<\beta<\infty$ 为固定常数。以下取
$$
    g=g_r,\quad c=c_r,\qquad
    P=\delta_0/\sqrt g,\quad W=\sqrt g\,h_s,
        \qquad X=\delta_x/\sqrt g,\quad Y=\delta_y/\sqrt g .
$$
大写字母作腿时指相应非负窗。记
$$
   M(L)=\left\langle \prod_{F\in L} z_F\ e^{\bar z_W}\right\rangle,\qquad
   A_j=M(P^j)=\frac{\langle z_0^j\bar z_{h_s}^j\rangle}{j!}.
$$
另设 $A_2\gtrsim c$，且 $I$ 内每一点的轨道均能取到[六点条件 (3)](../positive/orbit.md#多组双标记与额外-k-根)的六个点，$I_j=\delta_{i_j}/\sqrt g$，该条件中的参数为 $c$，常数一致。此条件等价于在原点二点规范下应用该页，因正负腿等数。在普通红外振幅消失的分支，本页保留这一轨道条件。

按[实际时间](../traceaxis/active.md#普通链的绝对时间)给 $k$ 条指定的 $P\to W$ 普通桥，质量 $A_k$，归一后记 $\mathbb E_k$。写
$$
 t_k(y)=\frac{\mathbb E_k T_y^1}{b_r},\qquad
 \lambda_k(Y)=\frac{\langle z_P^k\bar z_Y\bar z_W^{k-1}\rangle}{k! A_k}.
$$
则 $k=3,4$ 有
$$
 \boxed{\quad
    \frac1{|I|}\sum_{y\in I}\lambda_k(Y)
             \ \lesssim\ \frac1{|I|}\sum_{y\in I}t_k(y)
             \ \lesssim\ 1 .
       \quad}                                                       \tag{1}
$$
特别对于 $I$ 支撑的归一内壳 $h_r$，若 $h_r(y)\lesssim 1/(r^3 g_r)$，则
$$
       \frac{\langle z_0^k\bar z_{h_r}\bar z_{h_s}^{k-1}\rangle}
            {\langle z_0^k\bar z_{h_s}^k\rangle}\lesssim1,
        \qquad A_k\gtrsim\frac{\langle z_0^k\bar z_{h_r}^k\rangle}{k!}.
$$
第二个不等式由[反端实根的算术几何平均](../replica/ward.md#固定图上一个相对估计)。没有 $\log(1/c_r)$ 或 $\log(1/A_{k-1})$ 费用。

## 在同一个真点保留两枚负腿

以下各次交换和交错先在有限连通图使用，取热力学极限时所需比值均为固定次数的物理读数。有限表正性也可在固定格点先保留指定的有限路径得到。定义
$$
       U_k(y)=\frac{\langle z_P^k\bar z_Y^2\bar z_W^{k-2}\rangle}{(k-2)!}.
$$
有
$$
 \boxed{\quad
     \lambda_k(Y)\lesssim t_k(y),\qquad
     U_k(y)\lesssim A_k\,c\, t_k(y)t_{k-1}(y)\qquad(k=3,4).
       \quad}                                                       \tag{2}
$$

先说明 $M(P^j,Y^2)\gtrsim A_j c$ 对 $j=2,3,4$ 成立。[轨道比较 (4)](../positive/orbit.md#多组双标记与额外-k-根)给 $M(P^j,Y^2)/M(P^j,Y)\gtrsim c$。还有 $M(P^j,Y)/A_j\gtrsim1$。确实，在该页的六处各只固定第一枚，联合矩至少是固定正常数。因为每一处第二枚的追加比至多 $M(Y^2)/M(Y)\lesssim c$，由同号 Rayleigh 和 $V(Y,W)\asymp1$，后者用外壳二点或[分离磁核](../tensor/apply.md)在 $s$ 级的正下界。将六处全取二枚的下界除回即可。现在使用该页 (5)，每处的因子改成 $1+t\partial_{u_j}$ 一次。第零行在充分大固定的 $t$ 下，总次数均值超过五。插入 $j\le4$ 枚 $P$ 后均值仍超过一。由轨道对称及同号 Rayleigh，各处被选的概率至多 $t M(P^j,Y)/A_j$，所求下界成立。

在 $Y$ 处放两枚同向零标签 $\xi=2(e_1+\mathrm i e_3)$，取[一枚真点的交错 (2)](../positive/orbit.md#一枚真点的交错)的 $F_2(v)$。除去 $(-\mathrm i v)^{j-2}$ 后得
$$
          U_j(y)- 2\sqrt2\, j\, A_j c\,t_j(y)\,v^2
                           + M(P^j,Y^2)\,v^4 .
$$
每次切口多出 $1/g$，故中间项按 $b_r/g=\sqrt2 c$ 计。两个 $v^2$ 根记作 $\alpha_j\le\beta_j$。继续在 $P$ 方向偏导一次，原点重数从 $j-2$ 增到 $j-1$，实根交错给
$$
     0\le\alpha_{j-1}\le\alpha_j\le\beta_{j-1}\le\beta_j
                      \qquad(j=3,4).
$$
具体可在同一稳定式中保留 $P$ 的独立变量，先在 $\xi$ 方向偏导两次，随后对 $P$ 连续偏导；相邻式的比为实轴特化的对数导数。根可重合。于是 $\alpha_j\le\beta_{j-1}\lesssim t_{j-1}(y)$，再用
$U_j=M(P^j,Y^2)\alpha_j\beta_j$，按根和上控其中的 $\beta_j$ 即得 (2) 第二式。第一式直接用该页 (6)。

## 初始的二荷时间

有 $\sup_I t_2\lesssim1$。这里补出一般磁振幅下的单位。取非负普通窗 $Q$，支于 $r$ 级、与原点及 $I$ 均有固定比例间隙，取非零固定光滑形状乘 $1/(r^3\sqrt g)$。对两处二荷 $P^2,Y^2$，方向分别为 $e_1+\mathrm i e_2,e_1+\mathrm i e_3$，负源方向 $e_1-\mathrm i e_2$，采用[两窗降次 (1)](../replica/pencil.md#有限图的降次)，$F=W,\ q=Q,\ n=4$。此处
$$
          d_{4,0}\gtrsim c^2,\qquad
          d_{2,0}\lesssim c^2,\qquad d_{4,2}\lesssim c^2 .
$$
最高次的两处正腿全部接窗，可都换成平面正荷，只改固定颜色因子。第一式由[分离磁链 (2)](../tensor/apply.md#结论)及[允许体积磁窗的分离极限](../offdiagonal/window.md#排除一枚磁腿碰到二次标记)给出，极限中两处二荷各自接两根磁腿，两份势均有正下界。二次项有一条 $P,Y$ 之间的内部线，每种接法给两处各取一对相反号的二荷，普通腿取相应符号，故用[体积窗逐腿界 (1)](../offdiagonal/window.md#结论)。末式将窗换为 $Q+W$，再以同号 Rayleigh 将两处正二荷分开。每处接两窗的质量为 $O(c)$，内窗用同一逐腿界，外窗用[同号远腿 (1)](../arrival/remote.md#任意固定数目的同号远腿)，混合项用[单个远端 (2)](../arrival/remote.md#任意固定数目的同号远腿)中一个普通窗的估计。故降次给 $d_{2,2}\lesssim c^2$。这正是上节 $j=2$ 的中间项乘固定正数，结合 $A_2\gtrsim c$ 得证。

## 一枚额外普通腿

对普通窗 $F$ 置
$$
 \begin{aligned}
      R_k(F;y)&=\frac1{A_k}
          \left\langle z_P^k z_F\bar z_Y e^{\bar z_W}\right\rangle,\\
      U_k(F;y)&=\left\langle z_P^k z_F\bar z_Y^2 e^{\bar z_W}\right\rangle .
 \end{aligned}
$$
这里 $U_k(F;y)$ 比 $U_k(y)$ 多一根正腿，指数自动补对反端。若 $V(F,W)\lesssim1$，则
$$
                 R_k(F;y)\lesssim V(F,Y)+t_k(y).                    \tag{3}
$$
事实上
$$
       \langle z_P^k z_F e^{\bar z_{W+uY}}\rangle
         \le V(F,W+uY) M_{W+uY}(P^k)
         \le V(F,W+uY) A_k e^{k u\lambda_k(Y)}
$$
对 $u\ge0$ 成立，$M_{W+uY}$ 以新窗代替 $W$。取 $u=1/\lambda_k(Y)$ 只保留左侧的一次项，再用 (2)。

关键是固定两枚**负**腿 $Y$ 后，同号正变量仍满足 Rayleigh。于是
$$
             U_k(F;y) U_2(y)\le U_k(y) U_2(F;y).                   \tag{4}
$$
这是对 $\langle\bar z_Y^2 e^{z_f+\bar z_W}\rangle$ 先加两枚 $P$ 后，再加 $k-2$ 枚 $P$ 时比较追加 $F$ 的比。稳定性用[平面荷源逼近](../../continuity/cone-source.md#平面荷的逼近系数)，先在负源方向偏导两次，然后固定负源。没有用三种不同零方向在正实场下的同号 Rayleigh。

由[分离二荷 (3)](../tensor/apply.md#结论)，$U_2(y)=\langle z_P^2\bar z_Y^2\rangle\asymp c^2$。按[带背景四标签三角式 (1)](../../large-charge/labelexchange.md#三角不等式)，在两表上冻结 $P,\bar Y$ 各一枚，得
$$
 \begin{aligned}
   U_2(F;y)V(P,Y)\le 2\big(
       U_2(y)\langle z_P z_F\bar z_Y\bar z_W\rangle
       +\langle z_P^2\bar z_Y\bar z_W\rangle
                    \langle z_P z_F\bar z_Y^2\rangle\big).
 \end{aligned}
$$
$V(P,Y)\asymp1$，第二项的首因子 $\lesssim c$ 由[固定远端三点 (3)](../twoplane/regular.md#结论)给出。逐对抽取第一项中的普通四腿，合并 (2)、(4) 得
$$
 \boxed{\quad
   U_k(F;y)/A_k
       \lesssim c\, t_k(y)t_{k-1}(y)
          \left[1+V(F,Y)+c^{-1}\langle z_P z_F\bar z_Y^2\rangle\right].
       \quad}                                                       \tag{5}
$$

## 两处切口相近时保留一次距离增益

以下证明
$$
 \begin{gathered}
    d=1\vee(|x-y|_\infty\wedge r),\qquad D=r/d,\qquad x,y\in I,\\
    B_k(x,y)=
       A_k^{-1}\left\langle z_P^k z_X^2\bar z_Y^2 e^{\bar z_W}\right\rangle,\\[2mm]
   \boxed{\quad
      B_k(x,y)\lesssim c^2
        \big[D^{2\rho}+t_k(y)(1+t_{k-1}(y))D^{2\rho-1}\big].
       \quad}                                                       \tag{6}
 \end{gathered}
$$
若有 $V(X,Y)\gtrsim D$，用 $X,\bar Y$ 两枚作第二表即可。一般球面不能直接用 XY 的离轴下界，改用两组轴向近偶极。

先取 $d$ 足够大。固定 $3/2<\sigma<3$，写 $\mathcal B(l)=\max_{m\le l}(m/l)^\sigma b_m$。由 $r$ 处纪录及[普通增长 (1)](../twoplane/regular.md#结论)，
$$
      S=\frac{g_{\lfloor d/4\rfloor}}g,\qquad
        D\lesssim S\lesssim D^\rho,\qquad
            \mathcal B(\lfloor d/4\rfloor)/g\lesssim c D^\rho .
$$
下界用[逐点轴值比较 (6)](../../continuity/prediction.md#逐点的尺度比较)。上界用 $b_r/g\lesssim\mathcal B(\lfloor d/4\rfloor)/g_{\lfloor d/4\rfloor}$。

按[最先倍增的辅助距离 (2)–(5)](../twoplane/envelope.md#分离多点)取 $64\le a\le d/64$，令
$$
        A=g_a/g,\qquad B=\mathcal B(a)/g,\qquad
             A\ge L S,\quad g_{a/16}\lesssim g_a,\quad
             B\sqrt{S/A}\lesssim cD^\rho .                        \tag{7}
$$
$L$ 是充分大固定常数。必要时先缩小 $a/d$ 的允许上界以使辅助点到原点的距离仍与 $r$ 可比。取
$$
        v=x+a e_1,\quad w=y+a e_1,\quad
        V'=\delta_v/\sqrt g,\quad W'=\delta_w/\sqrt g .
$$
下文写 $[X^2\bar V'\bar Y]$ 等表示带号窗标签的乘积期望，每个窗都保留自己的规范。$V(X,V')=V(W',Y)=A$，两对之间的二点至多为 $S$。由四标签三角式，
$$
           [X\bar V' W'\bar Y]\gtrsim A^2 .
$$
所需另外几个普通上界为
$$
 \begin{aligned}
    [X^2\bar V' W'\bar Y^2]&\lesssim B^2 A ,\\
    [X^2\bar V'\bar Y]+[X W'\bar Y^2]&\lesssim B\sqrt{AS},\\
    [X^2\bar V'\bar W]+[P W'\bar Y^2]&\lesssim B,\\
    [X^2\bar Y\bar W]+[P X\bar Y^2]&\lesssim cD^\rho .
 \end{aligned}                                                      \tag{8}
$$
前两行用[带辅助腿的六点 (9) 与普通端三点 (8)](../../large-charge/tensorhardy.md#反射一对带辅助腿的双荷)。其中 $b_{a/64}\lesssim\mathcal B(a)$。后两行中有 $W$ 的项先在 $s$ 处用[固定远端 (3)](../twoplane/regular.md#结论)再求和，另两项在 $r$ 处以 $P$ 为远端使用同式。$|x-y|_\infty>r$ 时改用固定倍率的分离估计。

下面三次交换均使用[根式交换 (1)](exchange.md#结论)，次数固定时可平方后以常数倍的乘积之和作上界。不标注的阶乘均只涉及 $k$，可以并入常数。与 $B_k(x,y)$ 的第一表相配的第二表取 $X\bar V' W'\bar Y$，冻结 $X,\bar Y$ 各一枚。指定第一表余下的 $X$ 向第二表转移，因 $P$ 也为正号，不会把 $P$ 移走。分三种情况，简记 $t=t_k(y), u=t_{k-1}(y)$。

1. 与另一枚 $\bar Y$ 一起转移。用 (8) 首行与 (3)，除以第二表的下界，费用至多
   $$
                   C B^2(S+t)/A .
   $$
2. 与一枚 $\bar W$ 一起转移。第二表成为 $X^2 W'\bar V'\bar Y\bar W$，按[同点双抽取 (2)](exchange.md#同点双抽取也只付多项式)将 $X^2$ 与两枚伙伴抽走，另一腿与 $W'$ 相接。由 (8) 分别付
   $$
           B\sqrt{AS}\cdot C,\qquad CB\cdot A,\qquad
                    C c D^\rho \cdot S .
   $$
   最后一项也可改用 $[X^2\bar Y\bar W]\lesssim B$，因为 $\mathcal B$ 随半径不增。故第二表至多 $C B A$。第一表用 (5) 于 $F=X$，合计费用至多
   $$
                    C (B/A)c\, t u D^\rho .
   $$
3. 与第二表的 $W'$ 互换。第二表剩 $X^2\bar V'\bar Y$，除回分母至多付 $CB\sqrt{S/A}/A$。第一表为
   $$
           Z=A_k^{-1}\langle z_P^k z_X z_{W'}\bar z_Y^2 e^{\bar z_W}\rangle .
   $$
   再用 $W'\bar Y$ 作第二表并全部冻结，分母是 $A$，指定第一表的 $X$ 转移。它只能与 $\bar Y$ 或 $\bar W$ 同走。因此
   $$
       Z\lesssim
          \frac{[X W'\bar Y^2]}A R_k(W';y)
          +\frac{[X W'\bar Y\bar W]}A\frac{U_k(W';y)}{A_k}.
   $$
   由 (3)、(5)、(8) 及普通四腿上界，第三种情况合计费用至多
   $$
      C\frac{B\sqrt{S/A}}A
          \left[B\sqrt{S/A}(A+t)+ctu(1+A+B/c)\right].
   $$

三种情形代入 (7) 都满足 (6)。例如最后一项中
$B^2\sqrt{S/A}/A\lesssim c^2 D^{2\rho}/\sqrt{AS}\lesssim c^2 D^{2\rho-1}$。
上面使用的 $[X^2\bar Y\bar W]\lesssim B$ 在 $|x-y|_\infty>r$ 时同样成立，因为 $a\le r$。

对有限个小 $d$，包括 $x=y$，取 $v=x,w=y$，$A=S=B=1/g$ 作上界单位。此时 $V(X,V'),V(W',Y)\asymp A$，且
$[X\bar V' W'\bar Y]\gtrsim A^2$，后者由固定一两点的条件密度相对球面先验上下有界。由 $b_1>0$ 及 $r$ 处纪录，$1/g\lesssim cD^\rho$，又有 $D\lesssim A$。用普通逐对抽取即可得 (8) 及第二种情形所用的 $[X^2\bar Y\bar W]\lesssim B$。故同一交换仍给 (6)。同点异号腿全程按不同标号保留。

## 对较低一阶的时间分层

记 $\pi$ 为 $I$ 上的均匀概率。取 $E\subset I$、$m=\pi(E)$、$T=\int_E t_k\,d\pi$。若 $t_{k-1}\le L$ 于 $E$，$L\ge1$，则
$$
      T\lesssim L m^{1-\gamma},\qquad \gamma=(2\rho-1)/3 .          \tag{9}
$$
事实上对 $T$ 使用 Jensen，在第一条臂上先后放负、正二荷切口，得到
$$
   T^2\le
       \mathbb E_k\left(\frac1{|I| b_r}\sum_{y\in E}T_y^1\right)^2
       \lesssim \frac1{c^2}\int_{E\times E} B_k(x,y)\,d\pi(x)d\pi(y).
$$
这是[交替切口](transverse.md#同一份平面矩的两种保留)的二次情形，每个定标切口比实际时间多 $1/g$，$k!$ 仅为固定因子。对任意 $0<a<3$，有 $\sup_y\int_E D^a\,d\pi(x)\lesssim_a m^{1-a/3}$，按距 $y$ 最近的 $|E|$ 个格点求和即可。由 (6)，
$$
             T^2\lesssim m^{2-2\rho/3} + L m^{1-\gamma} T .
$$
因 $\gamma\ge\rho/3$ 得 (9)。

取 $k=3$，由 $t_2$ 的一致上界可用固定 $L$，故 $\int t_3\,d\pi\lesssim1$ 且 $\pi(t_3\ge l)\lesssim l^{-1/\gamma}$。在 $k=4$ 时，对 $t_3<1$ 及 $2^i\le t_3<2^{i+1}$ 分别用 (9)，得
$$
             \int t_4\,d\pi\lesssim 1+\sum_{i\ge0}2^{i(2-1/\gamma)}
                     \lesssim1
$$
因为 $\rho<5/4$。这证明 (1)。四荷结论所需的严格指数余量正是在这次分层时使用。
