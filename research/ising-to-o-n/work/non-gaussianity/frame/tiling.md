# 三个位置的相容性迫使两条弱臂的一访系数等于直连桥的一访系数

**研究推导，待复核。** 在[单弱端和两枚真标记](filter.md#结论)的三维零场最近邻球面、固定有限整数 $N\ge3$、偶周期磁化率端点及原温度周期热力学极限上，假定 W。取[小盒放大](zoom.md#结论)的双弱端，内端为 $3/2<\rho<2$ 的宽纪录，两外点 $w,w'$ 可以相同。再假定直连桥稀疏，即对每个固定内盒 $D$，
$$
      \frac1m\int (T_D/m_r)^2\,d\mu_{ww'}\to0,\qquad m_r=r^3 b_r .
$$
这里 $m$ 是双臂质量单位。仍先热力学再取所用纪录及放大极限，可用逼近到任意精度的偶周期图。

## 结论

用[一条弱臂取零](zero.md#单臂与双臂)的 $A_i,B_i,C_i$。$\simeq$ 表格点计数乘 $r^{-3}$ 后的绝对误差积分趋零，多点取乘积，一点在任意固定紧盒，多点先在两两分离的紧盒。则
$$
     \boxed{\qquad
       C_i\simeq A_i,\qquad (4\alpha-A_i)_+\simeq0,\qquad
       S_{ij}(k)\simeq\frac{K_{ij}}{G_{ij}}G_{jk}.
             \qquad}                                                \tag{1}
$$
末式沿用[格点终端](filter.md)的有序二访单位，$G_{ij}=G(y_i-y_j)$、$K_{ij}=K(y_i-y_j)$，$y_i=(i-o)/r$。它也适用于 $w'$。特别有常数 $\xi\in[1/2,1]$，
$$
            K=4\alpha^2\xi G^2,\qquad
                 B_i\rightharpoonup 2\alpha\xi                     \tag{2}
$$
于非零位移和位置的弱收敛意义，后一式用任意固定紧支连续位置权。未用双臂的一访上界或可积纪录。

## 三枚真点

记 $g=g_r,\ b=b_r$。用[双臂的两种编号](../overlap/discriminant.md#两个终窗)，取两个起端为 $w,w'$，以 $\Pi(k,j)$ 表分别终止在真点 $k,j$ 的未归一表。定义
$$
 \begin{aligned}
      P_i(j,k)&=A_i\int\frac{V_q(j,k)}{g}\,d\nu_i,\quad
          d\nu_i=\frac{2T_i}{m b A_i}\,d\mu_{ww'},\\
      X_{ik}^{\,j}&=\frac{2}{m b g}
           \left\{\int T_i^1\,d\Pi(k,j)+\int T_i^2\,d\Pi(j,k)\right\}.
 \end{aligned}
$$
$q$ 为直连桥的末图。两式逐项非负，$P_i$ 在后两个指标对称且半正定。$X_{ik}^{\,j}$ 只读通向 $k$ 的那条弱臂。这里用 $\Pi(k,j)$ 的原图格点腿，不带任何磁窗因子。三个格点互离时各量一致有界。确实两式都是
$$
        \frac{\langle z_w z_{w'}\bar z_i^2 z_k\bar z_j\rangle}
                          {m b g}
                   =P_i(j,k)+X_{ik}^{\,j}                           \tag{3}
$$
中的指定正项。把 $w-i$ 作辅助表，冻结这两枚腿后交换 $w'$，如[两点估计 (3)](../overlap/pinned.md#两枚互离标签)。分母为 $V(w,i)\asymp g_R$。输出的两列在换去 $i$ 时至多分别为 $C m b,Cg_R g$，在换去 $j$ 时为 $C m g,Cg_R b$，用[两团比较](../onset/pin.md)和[单弱腿的真点上界](filter.md#正常化与两枚固定二荷)。交换 $j,k$ 亦可。

写 $d\ell(k)$ 为 $r^{-3}$ 倍计数。在固定互离的 $I,J,D$ 中各取 $i,j,k$。用 $D$ 中非负非零光滑窗 $f$，由[第三色一阶式 (1)](../overlap/azimuth.md#结论)在 $u=v=0$ 读一次系数，
$$
          \int P_i(j,k) f(y_k)\,d\ell(k)\simeq A_i G_{y_j}(f).
                                                                    \tag{4}
$$
右侧有正底。后面还要让 $k,j$ 都在 $J$。由[直连标记后的磁矩 (1)](direct.md#结论)，对任一支在远离 $I$ 的固定光滑窗 $f$，
$$
        \iint P_i(j,k) f(y_j)f(y_k)d\ell(j)d\ell(k)
                        \simeq A_i G(f,f).                        \tag{5}
$$
因而在 $I\times J\times J$ 上对 $P_i$ 积分，先取极限上界，再令 $|y_j-y_k|\le\delta$ 的宽度 $\delta$ 趋零，所得为零。用光滑窗覆盖 $J$ 并在 (5) 中极化，按非负性用连续函数逼近即可，$G$ 局部可积。

## 缺一枚外腿与缺一枚内腿

取[报告的实三列](ray.md#定向的颜色)中三个独立未来零方向 $a,b_0,c$，使两两内积 $[\, ,\,]$ 皆为一。例如取 $(1,1,0)/\sqrt2,(1,-1,0)/\sqrt2,(\sqrt2,0,\sqrt2)$。用如下背景、两枚额外插入及格点检验：
$$
 \begin{aligned}
  \nu(F)&=\frac{\langle U_a(w)\,U_{b_0}(i)^2
                                U_c(j)\, F\rangle}{\lambda b\sqrt g},\\
  A&=(\lambda/m) U_a(w'),\qquad B=(\sqrt g/b)U_c(j),\qquad
  T_k(d)=U_d(k)/\sqrt g .
 \end{aligned}
$$
$\nu(1)>0$ 由实配对，格点图连通。不需要统一下界。依次按 $[a,d],[b_0,d],[c,d]$ 三个坐标记录 $-\nu(A T_k(d))$ 与 $-\nu(B T_k(d))$，得两行
$$
     \left(X_{ij}^{\,k},\ X_{ik}^{\,j},\ P_i(j,k)\right),
             \qquad
     \left(R_{ij}(k),\ S_{ji}(k),\ S_{ij}(k)\right).                \tag{6}
$$
例如第一行若 $d$ 接 $a$，另一枚外腿经 $i$ 走到 $j$，有两个臂编号和两种 $i$ 腿次序。若 $d$ 接 $c$，则两外腿同到 $i$。第二行若 $d$ 接 $b_0$，$w$ 发出的路必依次经过 $j,i$；若接 $a$，则留下末图圈。这里每个 $U$ 都带一个相同的 $\mathrm i$，每一对颜色收缩给一个负号，已按配对总数在式中处理。再有
$$
        -\nu(A B)=\frac4{m b^2}\int T_i T_j\,d\mu_{ww'}\simeq0 .
$$
确实六根腿相同方向之间不能配对，只剩两处标记都在直连桥上的两种次序，每处两种腿号。

(6) 各项有统一上界。还要估计对 $k,l$ 平均的 $-\nu(T_k(e)T_l(e))$。取覆盖 $D$ 的光滑非负内窗 $f$。对应未除背景单位的表有外端 $w$、二荷 $i$、普通点 $j$ 和两个磁窗腿。由[单弱腿真点上界](filter.md#正常化与两枚固定二荷)至多为 $C\lambda b\sqrt g$。转色时只须把 $i$ 两腿放在同号上，其余都是普通腿，各指定配法可逐项染成平面荷，代价为固定常数。这验证了[同向引理 (1)](ray.md#定向的颜色)。所以 (6) 的每个二阶子式都 $\simeq0$。严格地，若某个子式的三点误差积分有正下界，可选出一列 $i,j$，使上述 $-\nu(A B)$ 趋零而对 $k$ 的误差积分仍有正下界，与引理矛盾。

## 同一处的两个比值

用[格点终端 (1)](filter.md#结论)将 (6) 第二行改成
$$
                    (K_{ij},\ s_{ji} G_{ik},\ s_{ij} G_{jk}) .
$$
所有上界先在互离盒上使用。首、末两列给
$$
               K_{ij}P_i(j,k)\simeq s_{ij} G_{jk}X_{ij}^{\,k}.
                                                                    \tag{7}
$$
故可把 $s_{ij}$ 在零附近按一个固定正常数从下截住，改变量的格点一次积分趋零。事实上在 (7) 乘 $f(y_k)$ 对 $k$ 积分，左边由 (4) 有渐近正底，右边除 $s_{ij}$ 后一致有界。反向同理。此后可以先按 $I,J$ 及另外一座固定分离盒选择两份系数和截断，再用于任何第三盒。

置
$$
             d_{ij}=\frac{s_{ji}}{s_{ij}},\qquad
             e_{ij}=\frac{K_{ij}}{G_{ij}s_{ij}} .
$$
它们均有固定正上下界。由 (7) 和末两列分别有
$$
      X_{ij}^{\,k}\simeq e_{ij}\frac{G_{ij}}{G_{jk}}P_i(j,k),
          \qquad
      X_{ik}^{\,j}\simeq d_{ij}\frac{G_{ik}}{G_{jk}}P_i(j,k).
                                                                    \tag{8}
$$
这里 $d_{ij}$ 是一个比值，与[分置两枚标记](../overlap/discriminant.md)的交叉系数不同。

现在保持 $i\in I$，使 $j,k$ 同在 $J$ 且先相隔至少 $\delta>0$。由有限个分离小盒覆盖，(8) 可以分别用于 $(i,j,k)$ 与 $(i,k,j)$，两次都取按 $I,J$ 选好的系数。由于 $P_i(j,k)=P_i(k,j)$，得
$$
              (e_{ij}-d_{ik})P_i(j,k)\simeq0,\qquad
              (e_{ik}-d_{ij})P_i(j,k)\simeq0 .
$$
令 $l_{ij}=e_{ij}-d_{ij}$。故先固定间隙有 $(l_{ij}+l_{ik})^2 P_i(j,k)\simeq0$。由 (5) 和 $l$ 有界可去间隙。取支在 $J$ 的非负光滑窗 $f$，用半正定性，
$$
 \begin{aligned}
  0&\leftarrow\iiint (l_{ij}+l_{ik})^2 P_i(j,k)
                    f(y_j) f(y_k)\,d\ell(i)d\ell(j)d\ell(k)\\
   &\ge 2\iiint l_{ij}^2 P_i(j,k)
                    f(y_j) f(y_k)\,d\ell(i)d\ell(j)d\ell(k).
 \end{aligned}
$$
在最后一项把 $k$ 限制到 $f$ 有正底、又与所检验的 $j$ 区域有正距的一座小盒，按 (4) 有 $l_{ij}\simeq0$。可稍扩大 $J$ 以覆盖边界。于是
$$
       \frac{K_{ij}}{G_{ij}}\simeq s_{ji},\quad
       \frac{K_{ij}}{G_{ij}}\simeq s_{ij},\quad
                 e_{ij}\simeq d_{ij}\simeq1 .                      \tag{9}
$$
第二个式子用同一证明交换 $I,J$。这里不必假设 $P_i(j,k)$ 有逐点正底或接近确定的 $G_{jk}$。

## 返回时间系数

由 (9) 得到 (1) 末式。在 (8) 第二式对 $k$ 用 $f$，对 $j$ 用 $J$ 中另一枚非负光滑窗 $h$，两窗非零且支撑分离。用 (4) 得
$$
       \iint X_{ik}^{\,j} f(y_k)h(y_j)\,d\ell(j)d\ell(k)
                      \simeq A_i G_{y_i}(f) L(h).
$$
确实对 $k$ 的测试 $f G_{ik}/G_{jk}$ 在分离盒上由一个一致紧的连续窗族给出，在 (4) 用有限网即可。左端按[平滑终窗的单对响应 (6)](../blocktilt/rank.md#扣掉直配后的两臂一访)又为 $C_i G_{y_i}(f)L(h)+o_{L^1}(1)$。比较得 $C_i\simeq A_i$。由[精确零点 (1)](zero.md#单臂与双臂)，
$$
                      C_i\ge 2\sqrt{\alpha A_i}-o(1)
$$
和 $A_i$ 的正底，得 (1) 中间式。

最后对单弱桥的两个时间位置和终窗同时作光滑平均，按[单弱桥有序二访 (1)](../arrival/transfer.md#宽纪录上的结论)有
$$
               \frac{K(x-y)}{G(x-y)}G(y-z)
                      =4\alpha\,u(x)G(x-y)G(y-z)
$$
在互离点几乎处处成立，$u$ 为该页一访的密度。这里用 $V(w,f)/\lambda\to\int f$，所以该页的端点密度按此单位为一，有 $\alpha/2\le u\le\alpha$。用共同光滑包络作主窗，再按线性性撤去归一即可。由 $G>0$ 和交换 $x,y$ 得 $u$ 为常数，写成 $\alpha\xi$。分离核连续，第一式延至全部非零位移。按 $B_i=2\int T_i\,d\mu_{wf}/(\lambda b p_i)$ 和同页一访式，第二式成立。这证明 (2)。
