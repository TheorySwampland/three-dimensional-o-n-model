# 从真空流温导到横向频率的反向比较

研究推导，待复核。三维最近邻零场铁磁 XY。沿用[接线环](annulus.md)的 $\beta_\chi\le\beta\le\beta_c$、$q_\beta(L)=L g_L^2/b_L$ 及[角流张量](../neutrality/tensor.md)的 $K_\beta$。用键中点的 Fourier 约定，$\xi_j(p)=2\sin(p_j/2)$。定义全格的
$$
 \begin{aligned}
   Z_L&=\sum_{x\in Q_L}G(x)^2,\qquad
   D_L=L^{-6}X_{4L}\sqrt{Y_{4L}Z_{4L}},\\
   q^\circ_\beta(L)&=L\,g_{8L}^4/D_L .
 \end{aligned}
$$
由[闭温带相对幂](inherit.md)，$Z_L\asymp_\beta L^3g_L^2$，故 $D_L\asymp_\beta g_L^2 b_L$、$q^\circ_\beta(L)\asymp_\beta q_\beta(L)$。保留 $q^\circ$ 时，以下主不等式的常数不需要各温度的相对幂一致。

## 结论

有共同 $c>0$，对 $\beta_\chi\le u<v\le\beta_c$、整数 $L\ge1$ 和任何 $0\ne p\in[-\pi,\pi]^3$，
$$
 \boxed{\quad
     \widehat K_v(p)-\widehat K_u(p)
       \succeq c\,\Pi_{\xi(p)^\perp}\,
         \frac{\min(1,L^2|p|^2)}{L}
                          \int_u^v q^\circ_\beta(L)\,d\beta .
       \quad}                                                       \tag{1}
$$
特别写 $c_\beta(t)=\widehat K_{\beta,11}(0,t,0)$。在假设的开温带，
$$
 \boxed{\quad
      \int_u^v q^\circ_\beta(L)\,d\beta
       \lesssim L\,[c_v(1/L)-c_u(1/L)]\lesssim 1 .
       \quad}                                                       \tag{2}
$$
末步用[角流谱的统一上界 (1)](../../../ising-to-o-n/work/xy-cft/oddgain/spectrum.md)，只需 $\beta_c$ 处的上界。该文用全尺度增长、H、原格混合核和整数净流守恒，均按[同温度的聚点输入](inherit.md#逐聚点使用)取得。对任一列 $L\to\infty$，若两个端点的归一低频系数之差趋零，则左边也趋零。这里没有额外的时刻平均或对数损失。

## 有限图的探针

取任意有限连通 XY 图，正耦合 $J$，给边定向。写 $I$ 为整数净流，$\mathcal E(A)=\mathbb E (A\cdot I)^2$ 为实边表 $A$ 的相位曲率。对单位源 $x-w$，以 $L_A(x,w)$ 表示此散度下 $A\cdot I$ 的条件均值，流出取正，$L_A(x,x)=0$。取任意顶点概率 $\lambda$，置
$$
 f(x)=\sum_w\lambda_w L_A(x,w),\qquad
 B_{ij}=\sum_{w,z}\frac{\lambda_w\lambda_z\,
                C(i+j-w-z)G(w,z)}
          {G(i,w)G(j,w)G(i,z)G(j,z)} .
$$
对每条边 $e=i j$ 有
$$
 \boxed{\qquad
        (A_e+f(j)-f(i))^2
                \le B_{ij}\,\partial_{J_e}\mathcal E(A).
       \qquad}                                                     \tag{3}
$$
因此若整组边用同一个 $\lambda$，所有带源均值组成**同一个梯度**。即使 $L_A$ 的大小完全未知，沿回路相加也自动消去。

用[真空流的增边恒等式 (4)](../../../ising-to-o-n/work/continuity/cumulant.md#增边导数)中的两份独立流，记 $M$ 为合并重数。给定 $M$，和方向 $\alpha$ 与差方向独立，都是有编号边上的均匀平衡定向。对 $e$ 上编号副本 $a$，删除它后的定向数记为 $N_P$，下标为散度。令
$$
 d_a=\mathbb E[\alpha_a(A\cdot\alpha)\mid M],\qquad
 p_a(w)=N_{i+j-2w}/N_{i-j}.
$$
$A\cdot\alpha$ 将每条边的所有副本计入。分母正，因删前有平衡定向且可整体反向。以 $\mathcal S$ 表对 $a$ 求和再对 $M$ 平均，则
$$
 \begin{aligned}
 \mathcal S d^2&=2J_e\,\partial_{J_e}\mathcal E(A),\\
 \mathcal S[p(w)p(z)]&=2J_e C(i+j-w-z)G(w,z),\\
 \mathcal S[d\,p(w)]&=2J_e G(i,w)G(j,w)
                        [A_e+L_A(j,w)-L_A(i,w)] .
 \end{aligned}                                                      \tag{4}
$$
首式即所引恒等式。后两式将[单标记计算 (3)](../../../ising-to-o-n/work/infrared/sharpness/voltage.md#双副本与副本标记)的两个标记点分开。删前每层定向数为 $2N_{i-j}$，指定一枚副本取下后的重数因子为 $J_e/2$。两层分别取散度 $i+j-2w,i+j-2z$ 时反解为物理散度 $i+j-w-z,z-w$。最后一式将和方向被删的箭头固定为正，整体反向给同一贡献。余下的和散度为 $j-i$，差散度为 $i+j-2w$，故物理散度是 $j-w,w-i$，被删箭头另给 $A_e$。这也说明若删后有某个带标记定向就能补成平衡重数，各顶点的度数奇偶已满足。将 $p_a(w)$ 乘 $\lambda_w/[G(i,w)G(j,w)]$ 再求和，对 $d_a$ 用 Cauchy 即得 (3)。

## 在一盒内取同一份概率

在全格的固定平移盒 $Q=Q_L+x_0$ 内用均匀 $\lambda$，只看两端在 $Q$ 中的边。此处系数 $B_{ij}$ 先取自由极限，分母每一项的每枚普通二点至少 $g_{8L}$。有
$$
              B_{ij}\lesssim D_L/g_{8L}^4 .                         \tag{5}
$$
事实上[有界移荷 (4)](../../../ising-to-o-n/work/infrared/sharpness/charge.md#移动有限个单位荷)将 $i+j$ 换成 $2i$。平移 $i,w,z$ 同一位移遍及 $Q_L$，以非负性把三个点的和都放大到 $U=x_0+Q_{2L}$，分子平均至多为
$$
      C L^{-9} \mathbb E\Big[
         \Big(\sum_{k\in U} z_k^2\Big)
         \overline{\Big(\sum_{w,z\in U}G(w,z)z_w z_z\Big)}
                          \Big].
$$
首因子的二阶矩至多 $|U|Y_{4L}$。记 $G_U$ 为块矩阵，第二因子的二阶矩由复 Wick 至多为 $2\operatorname{Tr}(G_U^4)\le 2 X_{4L}^2 |U| Z_{4L}$。这就得到 (5)。

对若干顶点不交的此类盒，定义
$$
          B_Q(A)=\inf_f\sum_{i j\ {\rm 内边}}
                            |A_{ij}+f(j)-f(i)|^2 .
$$
每条无向边只算一次。对紧支边表 $A$ 在有限自由盒中用 (3)，各盒使用各自的 $\lambda$。在 $[u,v]$ 积分时只留这些内边，先用有限图的 $\max B_{ij}$ 取倒数，再取自由极限。固定 $L$ 和有限批盒时各系数收敛，非负下界用 Fatou。相位曲率本身只读有限多格键关联，故得
$$
      (A,(K_v-K_u)A)\gtrsim
             L^{-1}\int_u^v q^\circ_\beta(L)\,d\beta
                         \sum_Q B_Q(A).                             \tag{6}
$$
复边表在实虚部各用一次即可。

## 在盒内读平面波

取 $A_i(x)=t_i e^{\mathrm i p\cdot(x+e_i/2)}$。对方向 $i\ne j$，边长
$m=\min\{L,\lfloor\pi/|p|_\infty\rfloor\}$ 的正方形，其环流的模为
$$
     \left|\sum_{k=0}^{m-1}e^{\mathrm i k p_i}\right|
     \left|\sum_{k=0}^{m-1}e^{\mathrm i k p_j}\right|
                    |\xi_i t_j-\xi_j t_i|
        \ \gtrsim\ m^2|\xi_i t_j-\xi_j t_i| .
$$
这由单位方格相加，且 $m|p|_\infty\le\pi$。加任何梯度不改变环流。在每个 $Q$ 内可用至少 $c L^3$ 个平移，每条边最多被 $C m$ 个这样的方形边界使用。各回路 Cauchy 后求和，再对三个坐标对相加，得到
$$
            B_Q(A)\gtrsim |Q|\min(1,L^2|p|^2)
                                      |\Pi_{\xi^\perp}t|^2 .
$$
在一个大盒中截断平面波，以 $Q$ 作不交平铺。对 (6) 除以大盒体积再扩大，大盒左端由[实空间绝对可和 (1)](../neutrality/tensor.md)收敛到 Fourier 二次式。即得 (1)。

[原有的平方下界 (5)](../../../ising-to-o-n/work/continuity/cumulant.md#增边导数)在 $p\asymp1/L$ 只给 $L^{-2}$ 阶。这里按相对幂，$q^\circ_\beta(L)\gtrsim_\beta L^{-1/2+\epsilon}$，因为 $b_L\le Cg_L$。所以 (1) 在任一非退化闭子温带上至少给 $c_{u,v}L^{-3/2+\epsilon_{u,v}}$ 的横向增量。可在正测度子集上取共同常数和正指数，再积分即可。仍缺的是在整个开隙上排除 $q^\circ$ 逐渐变小。
