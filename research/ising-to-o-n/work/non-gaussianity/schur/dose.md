# 大剂量下临界偶周期图的整体 Schur 比较

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$。令 $J_{ij}=\beta$ 在最近邻边上，对角为零，作用中每条无向边只计一次。取[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta=\beta_*$，不假设 W，不把该端点等同于自发磁化阈值。这里证明[软势比较 (1)](../fock/leaf.md#两种全图命题等价)在**每个位置剂量都足够大**时有严格余量。只在一面加大剂量的情形不在结论内。

## 结论

在偶周期边长 $L\ge4$ 的立方体上，置
$$
   z=s^1+\mathrm i s^2,\quad \alpha=N/2,\quad
   g_{ij}=\mathbb E\, s_i\cdot s_j,\qquad
   V_{ij}=\mathbb E z_i\bar z_j=g_{ij}/\alpha,\qquad
   \chi_L=\sum_y g_{0y}.
$$
给定非负数表 $t$，记 $T=\operatorname{diag}t$，用[普通桥实际时间](../traceaxis/active.md#普通链的绝对时间)定义
$$
        V_t(i,j)=\int e^{-t\cdot\ell(\gamma)}\,d\mu_{ij}(\gamma),
        \qquad |\mu_{ij}|=V_{ij}.
$$
这里 $\ell_i$ 包含初次及末次停留。记 $B=6\beta_*$，$\delta=2/(1+B^2/(2N))$。则在指定端点周期极限态下，
$$
       \boxed{\qquad B(1-g_{0,e_1})\ge N-2+\delta .\qquad}           \tag{1}
$$
且存在有限 $L_0,t_0$，对所有偶数 $L\ge L_0$ 及 $\min_i t_i\ge t_0$，有
$$
       \boxed{\quad
        0\prec V_t^{-1}\preceq V^{-1}+T-\tfrac{\delta}{8}I,
        \qquad V_t\succeq (V^{-1}+T-\tfrac{\delta}{8}I)^{-1} .
          \quad}                                                      \tag{2}
$$
两个常数可以依赖 $N,\beta_*$。这里先得有限图上的整矩阵序，读出任意固定支撑的二次型时再送偶周期体积。这里并不要求所有 $t_i$ 同阶。

## 钉住一点后观察整颗星

先取任意有限图，令 $B_i=\sum_j J_{ij}\le B$，$D_i=\sum_jJ_{ij}g_{ij}$。有逐项比较
$$
      \boxed{\quad
       (N-2+\delta)g_{iy}\le
           \sum_j J_{ij}(g_{jy}-g_{ij}g_{iy})
                                \le N g_{iy}\qquad(y\ne i).
       \quad}                                                         \tag{3}
$$
相对于[钉住单点的比较 (2)](../../dimer-hit/pin.md#单点条件均值和剩余项)，这里要先把沿 $i$ 的全部边加起来，得到左端严格多出的 $\delta$。

在删去 $i$ 的零场图上记 $H=\sum_j J_{ij}s_j$，再加场 $rH^1$，期望记为 $E_r$，写 $M_y(r)=E_r s_y^1$。$r=1$ 即给定原图 $s_i=e_1$，故 $M_y(1)=g_{iy}$，$E_1 H^1=D_i$。将场方向在第一、第二轴间旋转，微分得 $E_1[H^2s_y^2]=M_y(1)$，上标二代表第二个坐标。第一分量用 $M_y'(1)$，得
$$
     \sum_j J_{ij}g_{jy}=E_1[H\cdot s_y]
              =(D_i+N-1)g_{iy}+M_y'(1).                              \tag{4}
$$
若 $E_0[s_y^1 H^1]>0$，由[一枚外腿的交错](../traceaxis/tilt.md#与普通源相同的交错)，
$$
    \frac{M_y(r)}{r E_0[s_y^1 H^1]}
       =\int\frac{d\pi_y(u)}{1+r^2 u/2},\qquad
     0\le u\le E_0[(H^1)^2]\le B^2/N .
$$
这里 $\pi_y$ 是概率，根参数最大值不超过其总和加上指数项。对 $r M_y(r)$ 求导并令 $r=1$，得
$$
             \delta M_y(1)\le M_y(1)+M_y'(1)\le 2M_y(1).
$$
若分母为零，正耦合子图中没有从 $y$ 到 $\{j:J_{ij}>0\}$ 的路，各项均为零。与 (4) 合并即证 (3)。[D’Ambrosio 推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v1#page=2)在每张删点图上给非负磁窗的零场偶矩符号和上界，也适用于 [Qiu 注 7.3](https://arxiv.org/pdf/2612.26587v1#page=31) 的非负块二次倾斜。这里需要独立保留 $y$ 的边缘响应，故用了更具体的两源交错。

回到三维偶周期图，$D_i=D=B g_{0,e_1}$。对全部 $y\ne i$ 求和，因 $y=i$ 时 (3) 中项为零，得到
$$
         (N-2+\delta)(1-1/\chi_L)
             \le B-D\le N(1-1/\chi_L).                              \tag{5}
$$
在固定 $\beta_*$ 有 $\chi_L\to\infty$，见[固定温度的周期磁化率](../../os/vector/fixed.md#固定端点温度)。按[端点态](../../continuity/endpoint.md#定理)取极限便得 (1)。这是局部能量约束，没有使用 [D’Ambrosio 定理 1.4](https://hexagonmath.org/pdf/2612.07484v1#page=3) 中的红外单位方差正极限。其与指定态的关系见[两种单位](../onset/block.md#端点和两种单位)。

## 大剂量的短段

在任意有限球面图上，只需 $B_i\le B$。设 $b=\min_i t_i$，
$$
         a_i=\alpha-1+D_i/2,\qquad P=\operatorname{diag}a-J/2 .
$$
当 $b$ 充分大，有与点数无关的算子范数估计
$$
                V_t^{-1}=T+P+O_{N,B}(b^{-1}).                       \tag{6}
$$

令 $q_i$ 表实际平方半径，$Z(q)$ 是用这些半径的方向配分。把
$$
           w(\ell)=\prod_i(1-\ell_i)^{\alpha-1}
                                Z(\mathbf1-\ell)/Z(\mathbf1)
$$
在任何 $\ell_i\ge1$ 时置零。因球面配分的幂级数系数非负，$0\le w\le1$。若只有一处 $i$ 或两处 $i,j$ 在变化，且 $0\le\ell\le\mathbf1/2$，则
$$
           w(\ell)=1-\sum_k a_k\ell_k+O_{N,B}(|\ell|_1^2).
$$
确实变动只涉及两颗星，指数的一阶和二阶导数一致有界。对 $q_i$ 求导在全一处给出邻边能量的一半。

普通桥每次停留积分 $du\,e^{-t_i u}$，每一步给 $J_{ij}/2$，全部时间一起乘 $w(\ell)$。在 $T V_t T$ 中，零步对角项为
$$
             t_i^2\int_0^\infty e^{-t_i u} w(u e_i)\,du
                        =t_i-a_i+O_{N,B}(t_i^{-1}) .
$$
一步项为 $\tfrac12 J_{ij}(1+O_{N,B}(b^{-1}))$。这两处均可在半径减量超过 $1/2$ 后直接用指数尾。对 $m\ge2$ 步的项，去掉 $w$，两端的 $t_i,t_j$ 恰好消去首末两次停留积分，即使 $i=j$ 也是两次。因此这一项的每个行和至多 $(B/2)^m b^{1-m}$。于是
$$
             TV_t T=T-P+E,\qquad
             \|E\|_{\rm op}\le C_{N,B}/b .
$$
令 $A=P-E$。在 $b>\|A\|$ 时 $T-A\succ0$，且
$$
      V_t^{-1}=T(T-A)^{-1}T=T+A+A(T-A)^{-1}A .
$$
这给出 (6)，没有引入 $\max_i t_i$。

## 与红外界合并

在偶周期图上，[周期高斯支配](../../continuity/ergodic.md#一任何平移不变态的高斯支配)给
$$
           V^{-1}\succeq (B I-J)/2 .
$$
确实 $V$ 是单轴协方差的两倍，非零频用高斯支配的二阶项，零频上右边为零。由 (5) 得
$$
       V^{-1}-P\succeq
         \frac{ B-D-(N-2)}2 I
         \succeq \left(\frac\delta2-\frac{N-2+\delta}{2\chi_L}\right)I .
$$
选 $L_0$ 使最后括号至少为 $\delta/4$，再选 $t_0$ 使 (6) 的误差至多为 $\delta/8$，即得 (2)。

若只把 $S$ 上的剂量送至无穷，其余仍在 $t_0$ 以上，(2) 给出避开 $S$ 且继续支付其余剂量的比较。要到整张坐标面的[硬命中问题](contraction.md#在一张坐标面上实现)，还须把面外剂量降至零。式 (6) 这时不能截去所有两步以上的路。
