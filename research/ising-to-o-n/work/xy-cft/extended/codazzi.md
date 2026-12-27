# 三次层的定量 Codazzi 形式

**原格研究推导，待复核。** 三维临界自由 XY，固定任一伸缩不动磁聚点 $P$。在[共同远壁](terminal.md)、[同一实际表](flow.md)上，取[对称三次层的两点单位 (1)](shape.md#对称三次层的单位)。不限制对称磁三次层或非磁荷。全部速度和矩阵都在一份固定的实对称三次空间 $S$ 上。写
$$
      Z=Z_t^0,\qquad b_3=\mathfrak B(Z)=\mathfrak B_3(Z)|_S,\qquad
                \beta=\operatorname{sym} b_3 .
$$
用 $D_*$ 表下文选出的实对称矩阵，避免与空间 $S$ 混记。误差在足够小的固定邻域内共用，段端先保留固定步，$a=H_\nu+\sigma$，$M=m_I(t)$，$\omega=e^{-\lambda M}$ 可取 $\omega\le C \sigma^8$。参数次序见[远壁约定](terminal.md)。

## 结论

存在一份局部绝对连续的 $D_*$，以及在基点小复球的全纯函数 $\mathfrak D,\mathcal T,\mathcal A$，其中
$$
           \mathfrak D(Z_P)=0,\qquad
       \mathcal T(Z)=4\pi\mathcal T_0(Z),\qquad
                         \mathcal T(Z_P)=4\pi\mathcal C .
$$
$\mathcal T_0$ 是[同一正三角形的对称读数](shape.md#三枚三次标量腿)，故 $\mathcal T$ 处处完全对称，且是表的固定线性函数。取实际速度 $v$ 为[应力的梯度坐标](stress.md#结论)，则
$$
 \boxed{\begin{aligned}
      D_*&=\mathfrak B(Z)+O(a)=\mathfrak D(Z)+O(a^2),\\
      v'&=-D_*v+O(a^2),\\
      D_*'&=-\mathcal T(Z)(v)+\mathcal A(Z)(D_*,v)+O(a^2).
 \end{aligned}}                                                       \tag{1}
$$
三线性型的中槽放速度，另两槽给矩阵。$\mathcal A(Z)(D,w)$ 对实对称 $D$ 的复线性延拓及 $w$ 分别线性。在一个有固定范数余量的表空间中，有三份有界全纯三线性型 $\mathcal A_i(Z)$，使对所有 $f,w,g\in S_\mathbb C$，
$$
 \boxed{\quad
      \langle g,\mathcal A(Z)(D,w)f\rangle
          =\mathcal A_1(Z)(D f,w,g)
             +\mathcal A_2(Z)(f,Dw,g)
             +\mathcal A_3(Z)(f,w,D g).
       \quad}                                                         \tag{2}
$$
配对复双线性。特别三槽同限在 $|D_*|\le r$ 的谱子空间，(2) 只付 $Cr$ 乘三个槽范数。**不把其余特征值的大小带入这个上盖。** 在 (1) 的右端可将每个 $D_*$ 都换成 $\mathfrak D(Z)$，精度仍为二阶。若连左端也使用 $\mathfrak D(Z)$，则按两端积分读取，另付两个端点的二阶误差。这里给出的 $D_*$ 本身满足逐时刻几乎处处的微分估计。

## 同一远壁上的伸缩矩阵

取 $c>0$ 为[接触分解](identity.md#每一端的投影)中的小半径，可在图的常数选取时再缩小，使 $(c,2c)$ 落在[三次点对 (1)](outer.md#结论)的允许区内。把本单位的伸缩壳 $D_c^{(t)}$ 改成一份局部绝对连续的 $\widetilde D_c^{(t)}$，使
$$
 \begin{aligned}
        \widetilde D_c^{(t)}-D_c^{(t)}&=O_m(\omega),\\
       (\partial_t\widetilde D_c^{(t)}) W_3(t) f
       &=-\tfrac13\int_{\mathbb R^3}\dot L_c(y)
             \, W_3(t)f\;\tau^*_{Ry} W_3(t)v(t)\,d^3y
                           +O_m(\omega)\|f\| ,
 \end{aligned}                                                       \tag{3}
$$
其中 $L_c=3\chi_c+y\cdot\nabla\chi_c$，$\dot L_c=-y\cdot\nabla L_c$。首式也可乘回原点处的一枚 $W_3$；壳与中心严格分离。这里 $\partial_t$ 只微分伸缩壳。

具体地，将[真实应力系数 (1)](stress.md#结论)在整步 $t_j$ 的各分量记作 $c_{ij}(t_j)\in V_3$，使应力为 $W_3(t_j)c_{ij}(t_j)+O_m(\omega)$。由[应力网的倍率差 (4)](../copy/stress.md#逐尺度的自由壁界)及有限外行，
$$
      c_{ij}(t_{j+1})
        =T_3(t_j,b)c_{ij}(t_j)+O(\omega(t_j)).
$$
按[原格速度插值](stress.md#只有标量的梯度可以传过整段)把两个端值搬到前一步后作线性插值，再用 $T_3(t_j,t-t_j)$ 送到当前时刻。仍有同一精度的应力读法，且 $c_{ij}'+B_3 c_{ij}=O(\omega)$。在伸缩壳中直接用 $W_3(t)c_{ij}(t)$ 作应力。因 $W_3'=W_3(3+B_3)$，对 $R^{-3}W_3 c_{ij}$ 的微分只付指数尾，幂三精确抵消。其余微分只击中固定格点上的核 $y_b\partial_a\chi_c(y)$，将它换为 $y_b\partial_a\dot\chi_c(y)$，$\dot\chi_c=-y\cdot\nabla\chi_c$。可改回原来的应力，再按[真实壳差 (1)–(2)](green.md#一步恒等式)的两次格上分部。核支撑在固定分离的环内，网格误差及各处 $O_m(\omega)$ 均可先在小壁上读，得到 (3)。

令 $\lambda_t=P_S\lambda_{3,t}$，定义
$$
       M_*=\lambda_t\big((\widetilde D_c^{(t)}-3)W_3(t)|_S\big),
               \qquad D_*=\operatorname{sym} M_* .
$$
[远壁行 (1)](terminal.md#一张固定的远壁)的导数和 $W_3'$ 的两项给出
$$
       M_*'=[M_*,b_3]
                 +\lambda_t((\partial_t\widetilde D_c^{(t)})W_3|_S),
                 \qquad [A,B]=AB-BA .
                                                                    \tag{4}
$$
在原格中整段只有一张终端外行，其与内读数之间保留固定正距。因而微分时不必为每一张局部投影另付残差导数。

## 交换子的系数

有有界全纯的矩阵值线性行 $\mathcal K(Z)$，满足
$$
              M_*-b_3=\mathcal K(Z)v+O(a^2).
                                                                    \tag{5}
$$
确实在[固定壳接触 (1)](identity.md#每一端的投影)中取 $d=3$，则 $M_*-b_3=\lambda_t R_3-A_3^0+O(\omega)$，限制到 $S$。$A_3^0$ 的全纯读法按[接触与定标修正](insertion.md#接触与定标修正)，用定标的固定有限组图解出。对 $\lambda_t R_3$ 只需保留[向过去的高带解 (4)](green.md#向两端求和)，因为 $R_3$ 的其余列均低于三，[终端行 (1)](terminal.md#一张固定的远壁)准确消去它们。每一枚高带解的输入是一枚三次速度配一枚三次腿，附一条完整链。按[带投影的全纯读数 (6)](terminal.md#带投影的全纯读数)，加在外部的链仍可和，故能将真实表的取值时间统一冻结到 $t$，代价至多 $O(a)$ 乘一次速度。

在这些公式中对每一项保留其速度的偏移 $s$，再把 $v(t+s)$ 按[固定表折回式 (4)](flow.md#不改原表的另一种时间读法)改为 $e^{-s\mathfrak B(Z)}v(t)$。所有新增链的总长具有固定几何余量，偏移至多是总长加一的固定倍。预取 $\kappa,\nu$ 小，误差总和即 $O(a^2)$，余下的矩阵指数是有固定定义域的全纯运算。$A_3^0$ 中的远端同样用[插入的时间权 (2)](insertion.md#结论)。截断先按总长，$\omega$ 可按共同的较小指数读取。这就给出了 $\mathcal K$ 的构造，不需要对实际误差求导。于是
$$
     \mathfrak D(Z)=\operatorname{sym}
           \big(\mathfrak B(Z)+\mathcal K(Z)\mathfrak v(Z)\big)
$$
满足 (1) 的首行，由[三次两点 (3)](shape.md#固定半径上的-ward-式)及[实际速度读法 (3)](stress.md#结论)即可。又 $\mathfrak v(Z_P)=0$，由真应力无散及该读法中的可逆梯度配对。代入[速度方程 (2)](stress.md#结论)得 (1) 第二行。(4) 中的交换子现在是
$$
                [M_*,b_3]=[\mathcal K(Z)v,\beta]+O(a^2).
                                                                    \tag{6}
$$
两次替换都乘一次速度。取对称部分后，两项各有一份 $\beta$ 直接作用在外部一槽上。这里不能先把 $M_*$ 与 $b_3$ 的一次差笼统估去。

## 伸缩壳给完全对称的首项

置
$$
         j_c(z)=\tfrac13\int_0^\infty
                         \dot L_c(r) r^{z-1}\,dr .
$$
它是整函数且 $j_c(0)=1$，因为 $\dot L_c=-r L_c'$，$L_c(0)=3$。对 (3) 的每个位置用[点对的远壁系数 (1)](outer.md#结论)，乘回一次速度。三份槽依次为 $f,v,g$，于是
$$
 \begin{aligned}
  \big\langle g,\lambda_t((\partial_t\widetilde D_c^{(t)})W_3 f)\big\rangle
      &=-\left[g_0(\beta_3)^{-1}
              j_c(-\beta_1-\beta_2+\beta_3)
                     \mathcal T(Z)\right]\!(f,v,g)
                      +O(a^2)\|f\|\|g\| .
 \end{aligned}                                                       \tag{7}
$$
$4\pi$ 恰由方向积分给出。右边除去 $\mathcal T$ 前面的乘子是三个可交换槽矩阵的全纯函数
$$
            G(z_1,z_2,z_3)=g_0(z_3)^{-1} j_c(-z_1-z_2+z_3),
                        \qquad G(0)=1 .
$$
有 $G(z)-1=\sum_i z_i G_i(z)$，例如取 $G_i(z)=\int_0^1(\partial_iG)(s z)\,ds$。在 $\beta_i G_i(\beta)$ 中，先将 $G_i$ 的自变量全换成 $\operatorname{sym}\mathfrak B(Z)$（实际即 $\beta$），最外的 $\beta_i$ 换成 $D_*$ 在该槽的作用，代价 $O(a)$ 乘一次速度。交换子 (6) 的 $\beta$ 同样换成 $D_*$。这就把 (6) 和 (7) 的所有余项写成 (2)，在外面两槽取对称仍然保留这一性质。代入 (4) 即证 (1)。

全纯性在计算前固定的表参数间距内读取，所有函数都可在各自定义范围内再留出有限次微分的余量。$D_*$ 选择可依赖实际访问的远端，但 $\mathfrak D,\mathcal K,\mathcal T,\mathcal A_i$ 以及首项计算均不依赖该端点。若使用[实际平方速度可积](../equator/global.md#结论)，进入任一晚期段后删去两端趋于无穷的余量，(1) 中二阶误差的绝对积分都趋零。
