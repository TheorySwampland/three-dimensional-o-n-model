# 以有向格林核读出场开迹两端的方向差

**研究推导，待复核。** [自旋量的开迹](../../../../phase-diagram/work/thermal/route.md)给正场角响应留下一个反对称方向项。将该页上界中的对称图逆换成**真正的有向图逆**，可同时得到下界。这个版本允许精确打开两端，给每一端读一枚带符号的局部方向，并使任意靠近的两端能先扣去。最后一步在[零场三轴半径表](field.md)上适用于全部固定有限 $N\ge3$。还缺远处两端的有符号和估计。

## 端点能量的平方根

先在任意有限无自环铁磁图上工作。给定半径 $0<r_i\le1$，自旋为三分量，点场为 $h_i X_i$，$h_i>0$，正交轴为 $Y,W$，普通边强 $J_{ij}$。记
$$
       K_{ij}=\langle Y_iY_j\rangle,\qquad m_i=\langle X_i\rangle,\qquad
       \Gamma(f)=\tfrac12\sum_{ij} h_i h_j K_{ij}(f_i-f_j)^2 .
$$
按[自旋量双射](../../../../phase-diagram/work/thermal/spinor.md)取图，每份普通边副本有一对反向箭，每份场边副本有一来一回两支场箭。在普通点作双射，得到从场点到场点的开迹和闭圈。普通边和场边的参数为 $J_{ij}r_i r_j$ 与 $h_i r_i$。总入度 $n_i$ 含场箭。保留所有开迹上的箭，记保留图为 $H$，开迹用到的普通箭数为 $a_{ij}$，场边副本数为 $b_i$。取
$$
 \begin{aligned}
     d_i&=b_i+\sum_j a_{ij}=b_i+\sum_j a_{ji},\qquad D_b=\operatorname{diag}(b),\\
     L&=\operatorname{diag}(d)-a=D_b+S_0+B,\qquad
     S_0=\operatorname{diag}(d-b)-(a+a^\mathsf T)/2,\quad
     B=(a^\mathsf T-a)/2,\qquad G=L^{-1}.
 \end{aligned}
$$
逆只取在 $d_i>0$ 的活动点，余处补零。$S=D_b+S_0$ 在活动点正定。对任意确定实点表 $f$，写
$$
    {\cal W}(f)=\mathbb E (Bf)^\mathsf T G(Bf).
$$
则
$$
 \boxed{\quad
  \big|\sqrt{2\Gamma(f)}-\sqrt{{\cal W}(f)}\big|
     \le\big[\mathbb E f^\mathsf T S_0 f\big]^{1/2}
     \le\left[\sum_{\{i,j\}}J_{ij}(r_i m_j+r_j m_i)(f_i-f_j)^2\right]^{1/2}.
 \quad}                                                            \tag{1}
$$
也允许把几份势的左右能量各自相加后再开根，以及在外层共同平均。

事实上令 $u=G D_b f$，$D=f^\mathsf T D_b(f-u)$，则[开迹端点恒等式 (1)、(2)](../../../../phase-diagram/work/thermal/route.md#条件图与结论)给
$$
    \mathbb E D=2\Gamma(f),\qquad
    D=u^\mathsf T S_0 u+(f-u)^\mathsf T D_b(f-u).
$$
记 $w=(Bf)^\mathsf T G(Bf)$，$c=f^\mathsf T S_0f$。用 $(G+G^\mathsf T)/2=GSG^\mathsf T$，知 $w\ge0$。由 $u-f=-G(S_0+B)f$，在活动点计算得
$$
 \begin{aligned}
    D&= f^\mathsf T S_0 u+f^\mathsf T B u
       = f^\mathsf T S_0 u+w+(Bf)^\mathsf T G S_0 f,\\
    |D-w|&\le\sqrt c\,(\sqrt D+\sqrt w).
 \end{aligned}
$$
最后一项用 $S_0\preceq S$。故逐图有 $|\sqrt D-\sqrt w|\le\sqrt c$，再在平方可积空间中用三角不等式。第二个上界为[单箭的平均](../../../../phase-diagram/work/disorder/active.md#选取普通箭)，固定半径时无需另积分外轴。

## 确切的两端

在原图与双射上，选择两份**不同编号**的场边副本，首份在 $i$，末份在 $j$。要求从首份的出场箭开始的实际开迹，末箭为末份的回场箭。对所有这种有序选择求和。写 $\mathbb E^{ij}$ 为归一后的均值。未归一质量为
$$
                           2 h_i h_j K_{ij}.
$$
$i\ne j$ 时这是前引端点式。$i=j$ 时排除了同一份副本起讫的项。直接对两份选中副本，把两枚指定的场端颜色由正改为负。它们必须由同一开迹连接。对两份编号求和消去场边阶乘，留下自旋量的两个反号横向插入，质量为 $h_i h_j\langle(Y_i+\mathrm iW_i)(Y_j-\mathrm iW_j)\rangle$，给所列公式，也包括同点。质量为零时含该归一律的项约为零。

在这份标记图上，把选出的两份场边的四支箭从**计数**中去掉。普通箭及已经判定的开、闭归属不改。仍用 $n_i,d_i,L,B$ 表示删后计数。令 $E$ 为删后每个活动点均可沿保留箭到场点的事件。在 $d_i>0$ 时置
$$
        Z_i(f)=\frac{n_i+2}{r_i d_i}(Bf)_i,\qquad
        (Bf)_i=\tfrac12\sum_k(a_{ki}-a_{ik})(f_k-f_i).
$$
非活动点置零。再令 $c_{ij}=1$ 若 $i\ne j$，同点时
$$
             c_{ii}=\frac{n_i+3}{n_i+2}\frac{d_i}{d_i+1}.
$$
有
$$
 \boxed{\qquad
 {\cal W}(f)=\tfrac12\sum_{ij} K_{ij}
                      \mathbb E^{ij}[\mathbf1_E c_{ij} Z_i(f)Z_j(f)] .
 \qquad}                                                            \tag{2}
$$
带 $\mathbf1_E$ 的等式逐点对成立。若在**完整双和**中使用，也可删去 $\mathbf1_E$，但不可在删去指示后直接略去近处。

为证 (2)，固定未保留部分的双射，用[有向树计数 (3)](../../../../phase-diagram/work/thermal/diagonal.md#有向树计数)。删后保留图的无闭圈双射数为
$$
              \det L\prod_{k:d_k>0}(d_k-1)! .
$$
可限两端删后仍活动，否则 $Z_i Z_j=0$。补回两份指定场边后，双射数再乘指定首尾相接的概率。按[给定保留图的端点概率](../../../../phase-diagram/work/thermal/route.md#条件图与结论)的同一开迹换接，指定的出、入箭相接概率是 $(L'^{-1})_{ij}$，其中 $L'=L+e_i e_i^\mathsf T+e_j e_j^\mathsf T$。确实每个场点出箭和入箭均可分别换号重排，包括同点两份不同的编号。于是行列式连同该概率变成 $\operatorname{adj}(L')_{ij}=\operatorname{adj}(L)_{ij}$。该余子式不读两个所加的对角元。

当 $E$ 成立，这等于 $(\det L)G_{ij}$。若 $i\ne j$，场边编号求和、点阶乘变化和自旋量分母的变化合计多出
$$
            4h_i h_j r_i r_j\,
                    \frac{d_i d_j}{(n_i+2)(n_j+2)} .
$$
若 $i=j$，末因子改成 $d_i(d_i+1)/[(n_i+2)(n_i+3)]$。乘上两个 $Z$ 及 $c_{ij}$，再除以标记质量，恰得 (2)。

若删后不能到达场点，按普通箭的无向连通分块。每块保留普通箭的入出平衡，所以坏分块不带场边，且有向强连通。多于一块坏分块时伴随矩阵为零。恰有一块时，伴随矩阵只支在该块上且是全一阵的倍数。合并全部 $i,j$ 后，两个方向因子变成该块上 $\sum_i (Bf)_i$ 的平方，按入出平衡为零。这里在删后的同一份数据上重加场箭，阶乘倍率已经全部消去。故可以在完整和中放开 $E$。

## 单点与近端的费用

在三维偶周期图，取[三轴半径表](field.md#比较)的 $k=3$，先按原 $N$ 分量**零场**抽表，再在表内加实际场 $hX$，$0<h\le1$。$N=3$ 时半径为一。假设原模型 $m_*=0$，取 $0<\alpha\le1/2$ 使原体磁化 $M(t)\lesssim t^\alpha$。下文 $\mathbb E_0$ 包括上述两层和抽图。为免与逆矩阵混淆，周期边长记作 $l$。有某个 $\sigma>0$，使
$$
     \limsup_l V^{-1}\sum_i
                \mathbb E_0 [e^{C_0 n_i}d_iG_{ii}]
                      \lesssim_{C_0} h^\sigma                         \tag{3}
$$
对任意固定 $C_0$ 成立。这里外层半径没有按正场加权，需要在[原格林对角元证明](../../../../phase-diagram/work/thermal/diagonal.md#闭圈长度尾)中另处理小半径。

具体地，记 $\bar m_l(h)=V^{-1}\sum_i\int m_i(r,h)d\mu_l(r)$，则 $\limsup_l\bar m_l(h)\lesssim h^\alpha$，见[条件磁化 (5)](field.md#只看三轴剩余图上的稀疏记录)。局部总度有一致任意固定指数矩，只需把所涉边及场边的参数加倍若干次。由[格林对角元 (4)](../../../../phase-diagram/work/thermal/diagonal.md#允许经过指定点的额外闭圈)，给定半径时
$$
     \mathbb E[e^{C_0 n_i}d_iG_{ii}]
        \le \mathbb E[e^{C_0 n_i}(3/2)^{n_i}\mathbf1_{E_i}],
$$
其中 $E_i$ 指自身活动，或有经过该点的闭圈接触活动点。活动点总数的平均至多 $C V(\bar m_l(h)+h)$，由单箭平均及场箭期望。短于 $R$ 的闭圈使 $E_i$ 成立的点数至多 $R\sum_j n_j\mathbf1_{\{d_j>0\}}$，故平均密度至多 $C R(\bar m_l(h)+h)^{1/2}$。

对其余圈，令 $\epsilon=\alpha/4$，称 $n_i>C_1\log(2R)$ 或 $r_i<R^{-\epsilon}$ 的访问为坏。平均坏访问密度至多 $C(R^{-2}+R^{-3\epsilon})$，因为给定半径的度数一次矩一致有界，而零场单点为均匀球面。坏访问过半的圈可按坏访问数的两倍支付。给定图和半径，每一好访问的平均点时间至少 $c R^{-\epsilon}/\log(2R)$。取
$$
                     t=C_2 R^{-1+\epsilon}\log(2R).
$$
由[增场切圈](../../../../phase-diagram/work/thermal/cut.md#有限图计数)，所有闭圈的 $\log\cosh(t w_\gamma)$ 和的期望至多 $Vt\bar m_l(h+t)$，$w_\gamma$ 为该圈总实际时间。对好访问至少一半、长度 $|\gamma|\ge R$ 的圈，用 Jensen 并取 $C_2$ 充分大，其条件均值至少 $c t |\gamma| R^{-\epsilon}/\log(2R)$。所以最后一类的平均访问密度至多
$$
                       C R^\epsilon\log(2R)\bar m_l(h+t).
$$
取 $R=\lceil h^{-\alpha/4}\rceil$，固定 $h$ 先送周期长度趋于无穷。各项都有正幂下降，因为 $\alpha(1-\epsilon)>\epsilon$。在 $E_i$ 的估计中用 Cauchy 即得 (3)。

## 只剩分离的两端

取[两份势](field.md#只看三轴剩余图上的稀疏记录) $f^1,f^2$，各自一步差至多一。写
$$
  U_D(h,l)=\frac1{2V}
     \sum_{\ell=1}^2\sum_{d(i,j)>D}\int K_{ij}
         \,\mathbb E^{ij}[\mathbf1_E Z_i(f^\ell)Z_j(f^\ell)]
                                                   \,d\mu_l(r),
$$
其中 $d$ 为周期格图距离。若 $0<\epsilon_0<\sigma/3$，取 $D=h^{-\epsilon_0}$，则
$$
 \boxed{\qquad
     \left|\sqrt{2Q_3(h)}-
             \sqrt{[\limsup_l U_D(h,l)]_+}\right|\lesssim h^\eta
                         \quad\text{对某个 }\eta>0 .
 \qquad}                                                            \tag{4}
$$
事实上 (2) 逐点对给出被删项的原图表达。$G$ 的对称部分正半定，$|(Bf^\ell)_i|\le d_i$，故在 $d(i,j)\le D$ 上先把两种次序相加，再用 Cauchy 和 (3)，总损失除以体积的上极限至多 $C(1+D)^3 h^\sigma$。由 (1) 和 $\bar m_l$ 的上界，角响应与完整的 ${\cal W}$ 在每点开根后只差 $O(h^{\alpha/2})$。最后将两份势的曲率和除以 $V$ 换回 $Q_3(h)$，见[常偏移与势差](field.md#只看三轴剩余图上的稀疏记录)。

因此[体化学势的正幂增益](field.md#比较)等价于给 (4) 中保留下来的远端实数和以某个正幂的上界。这一判据中两端总质量为真实横向二点，方向需要读保留图。只给二点和或只给开迹总长度都没有计入两处方向相消。
