# 两根外腿间的桥在小盒中有正的杀死量

**研究推导，待复核。** 用[真点留下完整平方](anchor.md#初始的四次式只差常数)的有效图列、模型及选态。三维最近邻零场 $N=3,4$，先在偶周期磁化率端点取同温周期极限，取 W、$3/2<\rho<2$ 宽二荷纪录及严格向外幂。在一座有效的 $s$ 盒内取一座固定正比例格胞 $D$。可用的测量区留有固定比例间隙。取非负光滑磁窗 $f$，在 $D$ 邻域有正底。以下用实际格点标签 $P,W,F$ 表示两外腿及 $f$ 的定标磁腿，即 $z_F=S_f$ 等。归一为
$$
              V_q(P,F)=V_q(W,F)=1,\qquad
                    V_q(U,V)=\langle z_U\bar z_V\rangle_q.
$$
允许任意非负外腿，在知道旧资料及 $q$ 后取。不要求 $V_q(P,W)$ 有正底。

## 结论

若 $V_q(W,W)\lesssim1$，则
$$
   \boxed{\qquad
       \int \min(T_D/m_s,1)\,d\mu^q_{P,W}\ge c,\qquad
                 V_q(P,W)\ge c,\qquad m_s=s^3 b_s .
           \qquad}                                                 \tag{1}
$$
$c>0$ 可按原假设中固定的常数选取。**不归一这条新桥的质量。** 因此还原到原始窗，右端乘 $V_q(P,F)V_q(W,F)$。若 $V_q(P,W)$ 与这项乘积有可比的上界，则给出实际桥留下 $c m_s$ 时间的固定概率。以下先给两端均可任意弱的上界，只在一访下界时用 $W$ 的方差。

## 逐点留住两条普通行

在格点 $x$ 取
$$
    h_U(x)=\frac{V_q(U,x)}{\sqrt{g_s}},\qquad
    l_U(x)=\frac{\langle z_x^2\bar z_U\bar z_F\rangle_q}{b_s},
                           \qquad U=P,W .
$$
按[换胞与实际时间](../frame/adjacent.md#结论)，这四个量在 $D$ 内按 $s^{-3}$ 计数的总量均有界。给定 $M<\infty$，取格点集 $G\subset D$，要求在其上四个量都至多 $M$。可看完 $q$ 再选 $G$，不看新桥。断言对每个固定 $p\ge1$，
$$
     \boxed{\qquad
        \int (T_G/m_s)^p\,d\mu^q_{P,W}\lesssim_{M,p}1 .
     \qquad}                                                       \tag{2}
$$
当 $p=1$ 时逐点应用[一访的相对方向 (7)](../traceaxis/active.md#只需二荷探针的相对方向)。分母 $\langle z_x^2\bar z_F^2\rangle_q\gtrsim b_s$ 由有效图的分离角词给出。故 $x\in G$ 时
$$
                         \int T_x\,d\mu^q_{P,W}\lesssim M^2 b_s .
$$
以下用大奇数阶；中间阶在一次与该奇数阶间插值。

## 连做两次标签交换

按[弱腿的分格](../frame/stay.md#各内尺度的普通腿)取 $k$ 个标记，$k$ 为充分大奇数。分格公比为充分大的固定整数 $J_0$。当前子胞 $A$ 边长 $r\asymp s/J_0^j$，$x_1,\ldots,x_k\in G\cap A$ 两两相隔至少 $r/J_0$。用
$$
   I_i=\delta_{x_i}/\sqrt{a_r},\quad
   Y=\mathbf1_A/(r^3\sqrt{a_r}),\qquad
   S=2\sum_i\sigma_i I_i,\quad
   \sigma_i\in\{-1,1\},\quad \sum_i\sigma_i=1,\qquad
   I_+=\{i:\sigma_i=1\}.
$$
$C_q$ 仍按带标签的角表读取，$S$ 中每处有两枚同号腿。写
$$
       b_r^*=\max_{1\le v\le r}(v/r)^\rho b_v,\qquad
                u_r=\min(1,b_r^*/a_r),\qquad L=s/r .
$$
对 $r$ 在固定门槛以上，有
$$
  C_q\left(\sum_{i\in I_+}(I_i-Y)\right)\gtrsim 1,\quad
     V_q(I_i,Y)\lesssim1,\quad
                       C_q(2I_i-2Y)\lesssim L u_r .                \tag{3}
$$
直接用[普通分母 (2) 和单锚点 (3)](../frame/stay.md#只固定一个标记)。另有
$$
   V_q(U,I_i)\lesssim M,\qquad
                    C_q(2I_i-U-Y)\lesssim M L^3 u_r .
$$
事实上 $\sqrt{g_s/a_r}\lesssim1$，$Y\le C L^3 \sqrt{g_s/a_r}\,F$。又 $b_s\le b_r^*$ 且 $b_s\lesssim g_s\lesssim a_r$，故 $b_s/a_r\lesssim u_r$。

在 $S-P-W$ 与 (3) 第一份表间作[根式交换](../reconnect/exchange.md#结论)，冻结每个正中心的一枚真腿，先从 $-W$ 开始。用 $-Y$ 换走它时，第一表变成 $S-P-Y$，第二表只含普通腿，按上式及 (3) 付 $C M$。另一类让 $-W$ 带走一枚 $+I_i$，第一表变成 $S-I_i-P$。第二表先剥去除 $I_i$ 外的普通正腿。若 $W$ 已被使用，最后剩 $C_q(2I_i-2Y)$；若未用，则剩 $C_q(2I_i-W-Y)$。故第二表至多 $C M L^3 u_r$。这里从一开始可取 $M\ge1$。

用同一个辅助表从 $-P$ 再做一次交换。**第一次若已删掉 $+I_i$，该处剩下的一枚普通腿仍冻结在共同背景中。** 所以第二次同转移只能再选另一处双荷，费用仍按刚才两类计算。得到
$$
  C_q(S-P-W)\lesssim M^2 L^6
               \sum_{A'\subset I_+,\ |A'|\le2}
         u_r^{|A'|}
          C_q\left(S-\sum_{i\in A'} I_i-(2-|A'|)Y\right).
                                                                    \tag{4}
$$
常数可依赖 $k,J_0$。余下表始终有 $k-|A'|$ 枚真二荷，删一根的位置还有一枚普通真腿，双荷没有被误算成两个独立单点。

对每份余表在分离的 $x_1,\ldots,x_k$ 上求和，有
$$
    \sum{}^{*} C_q\left(S-\sum_{i\in A'} I_i-(2-|A'|)Y\right)
                         \lesssim L\, r^{3k} u_r^{k-|A'|}.         \tag{5}
$$
说明与原单锚点模板的差别。可固定其中任一处位置，将 $Y$ 放大到以之为心的 $2r$ 盒。按相对位置求和除以 $r^{3(k-1)}$，总权有界。每处双荷除以 $u_r$ 后，用[多真点](../frame/multi.md#结论)和[普通断口递推](../fock/pursuit.md#结论及沿用的输入)及其三分量版本，其余普通腿恰为两枚真点或窗，均在 $r$ 的单位且真点与其它中心有间隙。按[单锚点模板](../frame/stay.md#只固定一个标记)整体平移、在各层给 $L^{-1}$ 的可和权，即给 (5)。因此只需在有效尺度的固定阶检验中加入这些有限种类型；不对已读到的弱端再作任何带内估计。

## 求时间矩

由 (4)、(5) 乘回 $a_r^k$ 后，分离项在一个 $A$ 的总费用至多
$$
             C M^2 L^7 (r^3 b_r^*)^k .
$$
实际时间的奇数枚切口沿链交替放置正、负双荷，两实端用 $-P,-W$，按[交替切口](../twoplane/weak.md#分格自洽)即由上述分离项控制。置 $U_j=\sum_A\int T_{A\cap G}^k\,d\mu^q_{P,W}$。非分离部分由下一层同一项支付，系数只依赖 $k$，与 $J_0$ 无关。对至多 $C L^3$ 个胞求和，用 $r^3 b_r^*\lesssim L^{-(3-\rho)}m_s$ 得
$$
      U_j\le C_k U_{j+1}
                + C_{M,k,J_0} m_s^k L^{10-k(3-\rho)}.
$$
先取 $k(3-\rho)>12$，再取 $J_0>C_k+1$。底部每胞时间有界，用已证的一次矩得 $U_j\lesssim m_s$。经 $C_k$ 传回的倍数至多 $O(s)$，可由 $m_s\gtrsim s^{3-\rho}$ 吸收。这就证明 (2)，没有乘上一份可能很大的 $V_q(P,W)$。

## 一访的正底

对 $U=P,W$，若 $A\subset D$ 占至少 $1/4$ 的体积分数，则
$$
                s^{-3}\sum_{x\in A}h_U(x)\gtrsim1 .                \tag{6}
$$
确实按[换胞](../frame/adjacent.md#结论)，$s^{-3}\sum_D h_U\asymp1$。对每个 $x\in D$ 在 $A^2$ 中舍去两个位置与 $x$ 三者有两处高度差小于 $\epsilon s$ 的部分，$\epsilon$ 小固定，余下至少 $c s^6$ 对。由[分离词](../frame/chamber.md#结论)的真点式及 W，各对 $y,z$ 给 $\langle z_x^2\bar z_y\bar z_z\rangle_q\gtrsim b_s g_s$。所以 $\langle z_x^2\bar z_{\mathbf1_A}^2\rangle_q\gtrsim s^6 b_s g_s$。用[一访的负型](../traceaxis/active.md#一访的矩阵)及 $V_q(x,\mathbf1_A)\lesssim s^3g_s$ 得 $\int T_D\,d\mu^q_{U,\mathbf1_A}\gtrsim m_s V_q(U,\mathbf1_D)$。再用整胞二阶矩及 Cauchy 即为 (6)。

取足够小的 $c_0>0$ 和足够大的 $M$，两根 $h_U$ 皆至少 $c_0$ 且四个量都不超过 $M$ 的格点占至少 $1/4$。这里用 (6) 和各行的一次上界。取这些点为 $G$。若 $V_q(W,W)$ 有统一上界，按[任意第二根的 (2)](anchor.md#第二根可以任意弱)，在 $G$ 中只丢掉相对位置数趋零的部分即可要求 $\int T_x\,d\mu^q_{P,W}\gtrsim b_s$。故 $\int T_G\,d\mu^q_{P,W}\gtrsim m_s$。与 (2) 的二阶合用，在 $T_G/m_s$ 不超过充分大的固定常数 $L_0$ 的部分仍有同阶一次下界。此时 $\min(T_D/m_s,1)\ge T_G/(L_0 m_s)$，即得 (1)。在 $D$ 上加常数势 $1/m_s$ 得到的质量损失也有同一下界，因为 $1-e^{-z}\ge (1-e^{-1})\min(1,z)$。

若 $V_q(P,W)$ 有上界，还可截掉 $T_G/m_s$ 太小的部分，得到 $\mu^q_{P,W}\{T_D\ge c m_s\}\gtrsim1$。没有这项上界时，(1) 只计被杀死的质量，可以来自很短时间的累加。
