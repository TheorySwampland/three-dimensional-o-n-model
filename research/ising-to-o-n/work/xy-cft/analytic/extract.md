# 两份不动字母律的超一次差给出磁点的同一割线

**研究推导，待复核。** 固定三维临界自由 XY 的一份伸缩不动磁聚点 $Q$，另一份伸缩不动磁场 $P$ 在它的小邻域内。两者均用[固定正通道](../interior/ladder.md#固定的正向更新)，固定字母律 $q,p$，同一标记 $m^a$，单色单位距二点归一。磁维数为 $h=h_Q,h_P$，最低标记系数 $l=l_Q,l_P$ 保持严格正。取[有限内部群](anchor.md#选择有限内部群)后 $Q$ 的对称磁三次空间 $E_Q$ 全为内部不变标量初级，重数任意。假设 $0<d\to0$，$z\in E_Q$，$c_0>0$，$M$ 有限，有
$$
          |z|\le C d,\qquad
         |(p-q)f-D_z f|\le C d^{1+c_0}(1+r)^M\|f\|_\infty           \tag{1}
$$
对每个 $B_r$ 内字母柱成立。可用[整盒配对 (1)](../equator/reverse.md#结论)取得，取 $p_j=p$ 于所有整数步。每一份不动律有[共同规则的势列](../trial/orbit.md)。不需要 $P,Q$ 已处于同一可微曲线上。

## 结论

记 $G_P(x),G_Q(x)$ 为 $n$ 个互离点、同一颜色表的普通磁矩。对每个预定的 $n$ 及固定有界区域，存在常数 $\xi,\nu>0$，使
$$
 \boxed{\begin{aligned}
       h_P-h &=h'_z+O(d^{1+\xi}),&
       l_P-l &= l c_z+O(d^{1+\xi}),\\
       G_P(x)-G_Q(x)
             &=\mathcal V_Q(z)G_Q(x)+O_n(d^{1+\xi}),
                     &&\min_{i\ne j}|x_i-x_j|\ge d^\nu .
 \end{aligned}}                                                     \tag{2}
$$
$h'_z,c_z$ 是[远字母公式 (3)](mark.md#远字母首项的三个系数)的同一实线性函数。任意固定有限组点、有限组有严格间距的紧支窗乘积，以及有限个[切口](network.md#壁和腿)及其矩阵逆所构成的读数，都保持这一割线。更一般的窗见[填入全部小间距](collision.md)。

## 任意有限阶的标记消项

取任意固定 $A>2$。两份场中，列出首磁层以外介于首磁维数与 $A$ 之间的全部能量，合成集合 $\mathscr E$。只需取两份磁谱的并。由[首层隙](../screening/low.md)和[完整热迹](../copy/physical.md#结论)，可预先固定 $\delta>0$，使 $|h_P-h|\le\delta$，$\min\mathscr E>h+2\delta$，且 $|\mathscr E|\le C_A$。这里没有要求 $A$ 以下每个磁层都有固定秩。取实多项式
$$
     P_0(X)=\prod_{\lambda\in\mathscr E}
                  \frac{X-b^\lambda}{b^h-b^\lambda},\qquad
      P_*(X)=(1-P_0'(b^h)(X-b^h))P_0(X)
                          =\sum_{j=0}^{J} a_j X^j .
$$
则 $P_*(b^h)=1,\ P_*'(b^h)=0$。$J,\sum |a_j|$ 只付依赖 $A$ 的常数。先定 $A$，再将 $P$ 限在 $Q$ 的充分小邻域，可使 $P_*(b^{h_P})>1/2$。


在任意原字母格位置 $v$，对边长 $b^j$、以 $v$ 为中心的母胞，按 $K$ 做 $j$ 步，仅在本胞取输出标记的条件均值 $m_{j,v}^a$。选
$$
             B_v^a=\sum_{j=0}^J a_j m_{j,v}^a .
$$
不同位置的母胞层数可以不同。设 $x_i=v_i/N$，各 $v_i$ 为整数位置，$N$ 大，$\omega=\min(1,\min_{i\ne k}|x_i-x_k|)$，$N\omega\gg b^J$。对 $T=P,Q$ 分别有
$$
 \boxed{\qquad
      E_{q_T}\prod_{i=1}^n B_{v_i}^{a_i}
          =N^{-n h_T} l_T^n P_*(b^{h_T})^n G_T(x)
                    +O_{A,n}((N\omega)^{-A}).
        \qquad}                                                     \tag{3}
$$
$q_T=p,q$ 分别对应 $P,Q$。证明只用各腿分开计算的二阶误差。在一枚标记中心的半径 $\omega/8$ 欧氏球，按[各处重块 (2)](mark.md#各处使用不同的重块层数)第一行，每个 $m_j$ 生成的核由同一单位球上的有界 $M_T^a$ 缩小 $b^j/N$ 得到。投到该球面的能量 $\lambda$ 正好乘 $(8 b^j/(N\omega))^\lambda$。真空因变号为零，首磁层以外至 $A$ 全被消掉，余下在二阶至多 $C_A(N\omega)^{-A}$。首项是 $N^{-h_T} l_T P_*(b^{h_T})\phi^a(x_i)$ 对同一球面的预测。每一份原预测的上确界至多 $C_A$，首项的上确界至多 $C_A(N\omega)^{-h_T}$，后者由[全正预测](../aperture/principal.md#两种真实预测)。所以将各腿逐一换成首项时只付一次二阶，其余一律用上确界。由此得 (3)，没有用跨场高能投影的高矩。

## 只让两种标量随腿数变化

用同一组系数对[远字母首项 (3)](mark.md#远字母首项的三个系数)求和。因 $\sum j a_j b^{jh}=0$，
$$
  \frac{N^{nh}}{l^n}D_z\left(\prod_i B_{v_i}^{a_i}\right)
       =\mathcal V_Q(z)G_Q(x)
                    +n(c_z-h'_z\log N)G_Q(x)
                    +O_{A,n}(d N^{-\eta}\omega^{-C_n}).
$$
取
$$
              a_N=\frac{l_P}{l}P_*(b^{h_P}) N^{h-h_P},
                       \qquad b_N=c_z-h'_z\log N .
$$
这里 $b_N$ 仅表示实数。将 (1)、(3) 合并得
$$
 \begin{split}
    a_N^n G_P(x)&=(1+n b_N) G_Q(x)+\mathcal V_Q(z)G_Q(x)
                                    +O_{A,n}(\mathcal E),\\
    \mathcal E &= N^{nh+M}d^{1+c_0}
               +N^{nh-A}\omega^{-A}
               +d N^{-\eta}\omega^{-C_n}.
 \end{split}                                                        \tag{4}
$$
测试只占原表上半宽 $O(N)$，其模上界可依赖 $A,n$，不随 $N$ 增长。先取充分小的 $\zeta>0$，$N=\lceil d^{-\zeta}\rceil$，使 $(nh+M)\zeta<c_0/2$，会用到的 $n$ 一并计入。再取 $A$ 充分大使 $(A-nh)\zeta>2$。在 $\omega\ge d^\nu/2$ 上，最后取 $\nu>0$ 充分小，则 $\mathcal E\le C d^{1+\xi_0}$，某个 $\xi_0>0$。此时可取 $\xi_0<1/2$。


在 $(0,e_1)$ 和 $(0,2e_1)$ 取同色二点，正好在格上。第一份 $G_T=1,\ \mathcal V_Q(z)G_Q=0$，第二份为 $2^{-2h_T},\ -2h'_z(\log 2)2^{-2h}$。由 (4) 及 $|b_N|\le C d\log(e/d)$ 得
$$
        a_N=1+b_N+O(d^{1+\xi_0}),\qquad
                   h_P-h=h'_z+O(d^{1+\xi_0}).
$$
代回 $a_N$ 定义，$P_*(b^{h_P})=1+O_A(d^2)$，故 $l_P/l=1+c_z+O(d^{1+\xi_0/2})$。最后将 $a_N^n$ 消去，(4) 给出 (2) 的格上版本。这里用 $G_Q$ 和 $\mathcal V_Q(z)G_Q$ 的 $C_n\omega^{-C_n}$、$C_n d\omega^{-C_n}$ 上盖，来自[逐腿的球孔减项](fisher.md#球孔插入可按格胞分配)。可再减小 $\nu,\xi$ 吸收这些幂。两点的标量校准和 $n$ 点比较使用同一 $A$ 和同一 $N$。

## 从格点到连续位置

在每个坐标作一次单变量多项式插值，次数 $k-1$、$k$ 个近邻网格点，$k$ 固定且 $k\zeta>2$。张量积插值算子的模和有共同上界。普通 $G_T$ 各位置任意固定阶的单变量导数，互离时有 $C_{n,k}\omega^{-C_{n,k}}$ 界。确实把一枚磁点在半径 $\omega/10$ 的球内平移，留一半缓冲，[平移与球内嵌入](../stress/radial.md)给在外球面上的各阶二阶导数界，按该半径付 $h_T+k$ 次幂。也可由[整盒位置差分 (1)](../concentration/wall-motion.md#固定比例)对小壁的有界磁腿预测逐格传至极限。其它腿用逐腿预测上确界。故每份普通磁矩的插值误差至多 $C_{n,k}N^{-k}\omega^{-C_{n,k}}$。

对 $\mathcal V_Q(z)G_Q$ 只需一次正幂的连续性。将各孔取半径 $\epsilon<\omega/10$ 后作[一次减项](insertion.md#单位和局部减项)，误差至多 $C_n d\omega^{-C_n}\epsilon^\delta$。固定此孔时，位置一阶导数至多 $C_n d\omega^{-C_n}\epsilon^{-C_n}$，直接对一枚磁腿作上述球内平移，动孔的面项按面积计，$A$ 的代表和远尾分别按[分离及反演界](fisher.md#投影到字母)。取 $\epsilon=N^{-\eta_1}$，$\eta_1>0$ 充分小，$\nu$ 再小。于是距离 $O_k(N^{-1})$ 内的响应差为 $O(d^{1+\xi})$，$\xi$ 可再缩小。沿全部插值点使用格上结论即得 (2)。

各腿按自己的单位时，(2) 首行正给单位因子的微分。乘积、固定有限次可逆矩阵的逆及位置紧支积分按同一估计取一次差即可。特别在[解析表](spectrum.md)中任一批**固定的**图，包括其全部固定长度消元链的坐标，都有同一割线，误差为 $O(d^{1+\xi})$。还未把这里依赖点数的幂当作整张无限表的共同幂。
