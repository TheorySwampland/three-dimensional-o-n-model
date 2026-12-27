# 三荷点旁三臂时间的集中不需磁核平方可积

**研究推导，待复核。** 在[单中心分离公式](projection.md#结论)的三维最近邻零场球面、任意固定有限 $N\ge3$、偶周期磁化率端点同温周期热力学极限 $\pi$、W 及保留列上工作。另取[同时刷新](../rise/transit.md#把二荷比也计入纪录)的内档条件，即该文 (2) 在 $R=L^j$ 处能取 $K_j\lesssim k_R$，有 $\sigma<6,\nu>6$。按[共用内档表](../rise/range.md#任意固定阶数共用一张表)可用任意固定阶数。以下把[牛顿三臂的第一步](../replica/threeclock.md#一枚三荷和三条普通腿)改到宽纪录，不要求 $G^2$ 在原点附近可积。

## 结论

$A$ 是固定小空间盒，$U$ 是与 $A$ 由某个坐标面严格分隔的非负光滑紧支非零磁窗，格权 $U_j=U(j/R)/(R^3\sqrt{g_R})$。用 $\mathbf S=\sqrt2\,s$，$z=u\cdot\mathbf S$，$u=(e_1+\mathrm i e_2)/\sqrt2$，$v=\bar u$。取 $i/R=x\in A$，在[共表时间](../traceaxis/active.md#普通链的绝对时间)下读三根有标号的 $i\to U$，分别为 $p=1,2,3$。记
$$
 \begin{gathered}
    \int F\,d\mathcal I_R=\frac1{R^3\sqrt{k_R}}
                    \sum_{i/R\in A}\int F\,d\Pi(iU,iU,iU),\\
    L_p(w)=\frac1{R^3 b_R}\sum_j w(j/R)T_j^p .
 \end{gathered}
$$
每个 $R$ 先送体积。总质量趋于 $a\int_A (G U)(x)^3\,dx$，因指定质量为 $\pi[z_i^3\bar z_U^3]/6$，可用[真三荷投影](projection.md#结论)。

在任意指定开角区中可取 $n$ 个趋近 $x$ 的互离小壳非负光滑权 $w_{l,x}$，均为平移同一份 $w_{l,0}$，满足
$$
     \alpha\int G(x-z)w_{l,x}(z)\,dz=1,\qquad
      \alpha=1/\sqrt2,\qquad W_n^x=\frac1n\sum_{l=1}^n w_{l,x} .
$$
则
$$
       \boxed{\qquad
        \lim_{n\to\infty}\limsup_R
          \int\sum_{p=1}^3\left(L_p(W_n^x)-1\right)^2
                                       \,d\mathcal I_R=0 .
          \qquad}                                                  \tag{1}
$$
这里对三荷位置作了体积平均。小壳可以全在某一指定坐标开侧，只需同一份原角区在此开侧有非空内部。

## 固定小壳时排除相近的两个时间标记

先在 $A$ 的一个固定小扩大区 $D$ 读普通桥 $\Gamma:U\to U$ 的时间测度 $L$，单位同 $L_p$。使 $D$ 仍和 $U$ 隔开。每个固定阶数下 $L(D)$ 的矩有界，边长 $\delta$ 小胞的最大时间在先送格距再送 $\delta\downarrow0$ 时各固定阶趋零。

给出所用的分格。边长 $q\le R$ 的格胞内有 $h$ 个互距至少 $q/M$ 的标记，$h$ 为充分大奇数。对指定时间次序将桥切开，按交替正负二荷还原，每项由两端均为正的一份角表支配。以分开 $D,U$ 的镜面反射，普通窗侧只付有界四阶，标记侧由[二荷逐点权 (1)](../twoplane/envelope.md#分离多点)每处付 $C_{h,M}(R/q)^\rho b_R$，用的是 $R$ 的纪录。按[普通桥分格](../twoplane/average.md#普通桥分格)，记 $F(q)$ 为各胞内 $L$ 的 $h$ 次幂之和的未归一积分上极限，得
$$
        F(q)\le(54h^2)^h F(q/M)
                     +C_{h,M}(q/R)^{(3-\rho)h-3}.
$$
底档 $1\le q\le M$ 用 $T_i\le1$ 及 $R^\rho b_R\gtrsim1$。取 $M$ 充分大即可取 $F(q)\lesssim_{h,M}(q/R)^\epsilon$，$\epsilon>0$。用有限个最上层格胞及任意高阶即可。

给定 $\Gamma$，令 $V_{\rm end}$ 是末图一根实轴的二点，轴用 $\mathbf S$ 的单位。由[真实三荷一切口的高矩 (5)](../rise/transit.md#先让桥的一端留在远处)，
$$
      H=\frac1{R^3\sqrt{k_R}}\sum_{i/R\in A}T_i V_{\rm end}(i,U)
$$
在 $\Gamma$ 下的各固定阶矩有界。确实以 $U$ 代该处两份窗，分格只用窗在一侧、二阶有界，开块后再作条件期望。切开一次即见，前后两段作三臂中的任意指定两条时，两段上非负时间泛函的 $\mathcal I_R$ 积分可由 $\Gamma$ 上的相应放大值乘 $H$ 支配。这里放大指两段的时间各以全部时间代替，适用于时间的非负系数多项式，位置窗也可先取固定上界。故
$$
    \lim_{\delta\downarrow0}\limsup_R
      \int\sum_{p=1}^3\iint_{\substack{z,z'\in D\\|z-z'|<\delta}}
                          dL_p(z)\,dL_p(z')\,d\mathcal I_R=0 .       \tag{2}
$$
右侧所需的上界只是 $H L(D)$ 乘上固定倍的最大小胞时间。后文固定任一壳再用 (2)，不对随壳变化的上界常数作一致要求。

## 两枚无迹标记消去同壳闭圈

对对称无迹矩阵 $S$ 置
$$
                     D_j(S)=\mathbf S_j^\top S\mathbf S_j/2 .
$$
取额外颜色 $w=e_3$，以双线性缩并使用
$$
       S=vv^\top+vw^\top+wv^\top,\qquad
       T=uu^\top-(uw^\top+wu^\top)/2 .
$$
直接有
$$
 \begin{aligned}
    &\operatorname{tr} ST=0,\quad u^\top Sv=u^\top Tv=0,\quad
             u^\top STv=\tfrac12,\quad u^\top TSv=0,\\
    &u^\top Su=v^\top Tv=1,\qquad u^\top Tu=v^\top Sv=0 .
 \end{aligned}                                                     \tag{3}
$$
在 $z_i^3\bar z_U^3/6$ 上加两枚 $D_j(S),D_{j'}(T)$，$j\ne j'$，以非负对称权对两枚位置求和。应用[切口计数](../traceaxis/active.md#普通链的绝对时间)时，先沿每个二腿标记连通前后两线。每个标记的两种次序消去定义中的 $1/2$，在原链上插入相应的矩阵并用实际时间积分。两枚无外端的闭圈含 $\operatorname{tr} ST$，单枚闭圈含其迹，都为零。若原配对三条线都从 $i$ 到 $U$，不同臂各放一枚时为零，同一臂的两个次序分别付 $1/2$ 和零。若各有一条 $i$ 内连和 $U$ 内连，则每条内连至少用一个标记，唯一非零方向的乘积为一。尚余的 $iU$ 付 $u^\top v=1$。因此这个矩非负，至少给三臂上同臂两次时间之和的 $1/4$，其中两次时间限制为所取的位置对。这里对位置求和后用权的对称性合并先后两种次序，三根编号臂的 $3!$ 个原配法恰抵消外面的六。

取[向内选球](../frame/fan.md#相隔很远的尺度)的半径 $s\downarrow0$，满足 $G(t)\lesssim(s/t)^{\rho'}G(s)$ 于 $0<t\le s$，$\rho<\rho'<2$。在指定角区与 $s/2<|z-x|<s$ 的交内取固定形状的小球，$w_{s,x}$ 为其中光滑非负权，按结论归一，故
$$
      \|w_{s,x}\|_1\asymp G(s)^{-1},\qquad
      \|w_{s,x}\|_\infty\lesssim 1/(s^3G(s)).
$$
取两次权为同一份 $w_{s,x}$，各除 $R^3 b_R$，先限两点宏观距离大于 $\delta$。格距极限用[单中心公式 (1)–(2)](projection.md#结论)，$U$ 三枚普通窗全在对侧，固定 $\delta,s$ 后局部一致。令 $p=GU$。同臂一条线的连续费用至多常数乘
$$
    \iint G(x-z)w_{s,x}(z)G(z-z')w_{s,x}(z')p(z')\,dz\,dz'
                                                     \lesssim1 .
$$
这只用了中间单核在球内的平均至多 $C G(s)$。两条内连费用至多常数乘
$$
      \int G(x-z)^2 w_{s,x}(z)\,dz
                   \int p(z')^2 w_{s,x}(z')\,dz'\lesssim1 .
$$
剩余线只付有界 $p(x)$。由 (3) 没有 $G(z-z')^2$。用 (2) 去掉间隙得
$$
              \limsup_R\int\sum_{p=1}^3 L_p(w_{s,x})^2
                                  \,d\mathcal I_R\lesssim1 ,       \tag{4}
$$
常数对所有所选的 $s$ 一致。

## 不同壳之间

采用[三种实色与同号复色](../replica/threeclock.md#一枚三荷和三条普通腿)的两个插入。实色外端为 $X_iY_iZ_i X_UY_UZ_U$，每根实色取 $\mathbf S$ 的一根轴，$X,Y,Z$ 互异。复色外端仍为 $z_i^3\bar z_U^3/6$。实色取对角矩阵 $S$ 为 $(1,-1,0)$ 或 $(0,1,-1)$，复色取 $(1,1,-2)$，余色为零。三者分别对应系数向量
$$
            c=(1,-1,0),\quad (0,1,-1),\quad (1,1,1)
$$
和读数 $Y_c(w)=\sum_p c_p L_p(w)$。给定外端后，一枚标记 $D_j(S)$ 以 $w(j/R)/(R^3 b_R)$ 求和，按 $R^3\sqrt{k_R}$ 再对中心平均，精确给 $\int Y_c(w)\,d\mathcal I_R$。两枚用同一矩阵而用不同壳的权，得到 $\int Y_c(w)Y_c(w')\,d\mathcal I_R$ 加余图两无迹标记的配对。后一项非负，因为余图无迹二点是非负指定配对乘 $\operatorname{tr} S^2$。实色三条臂按颜色编号，复色各臂可任意编号。实色三根的乘积也是三次调和式。

固定 $n$，在上述好半径里先取外壳充分小，再依次取内壳充分小，使不同两壳之间有 $G(z-z')/G(z-x)=1+O(1/n)$ 及 $G(z-x)/G(z'-x)\le1/n$，这里 $z'$ 在较内壳。并令各壳有 $p(z)=p(x)+O(1/n)$。由 $G$ 正、连续且在原点发散可行。对一壳及任两异壳用 (1) 所引单中心公式，令 $M=a\int_A p^3$、$c_*=\sum_p c_p$，有
$$
 \begin{aligned}
       \lim_R\int Y_c(w_{l,x})\,d\mathcal I_R
                                      &=c_* M+O(1/n),\\
       \limsup_R\int Y_c(w_{l,x})Y_c(w_{j,x})\,d\mathcal I_R
                                      &\le c_*^2 M+O(1/n)
                                                   \qquad(l\ne j).
 \end{aligned}
$$
确实在 Wick 表，一枚标记在单臂上把 $p(x)$ 换为 $\alpha\int G(x-z)w(z)p(z)\,dz$。同臂两枚时由内向外的次序给 $p(x)+O(1/n)$，反序为 $O(1/n)$。闭圈费用至多常数乘两壳磁核小值对大值的比，也是 $O(1/n)$。没有同端内连，因为实色彼此不同且矩阵对角，复色用平面上的标量矩阵。

现在 (4) 控制平均平方中的对角档，代入即得 $\limsup_R\int(Y_c(W_n^x)-c_*)^2\,d\mathcal I_R\lesssim1/n$。三个向量张成，证明 (1)。
