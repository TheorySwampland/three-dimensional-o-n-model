# 周期有序相的压强误差小于二次幂一个正幂次

取三维最近邻单位球面铁磁，固定有限整数 $N\ge2$，固定有序点 $m=m_*(\beta)>0$。用[小正场环面](torus.md)的 $\Lambda,L,V$。零场周期立方体每点压强记 $p_L$，体压强记 $p_\infty$。在某根格轴上取时间周期 $a$，令 $K$ 为截面一步转移，用
$$
               H_\Lambda(h)=\log\operatorname{Tr}(K/\|K\|)^a
$$
计入齐次场 $hT$，$H_\Lambda=H_\Lambda(0)$。下文为研究证明，待复核。

**结论。** 有 $\alpha>0$ 使
$$
 \boxed{\qquad
    0\le p_L-p_\infty\le C L^{-2-\alpha},\qquad
                 H_\Lambda\le C V L^{-2-\alpha}.
       \qquad}                                                       \tag{1}
$$
热迹式允许任意长宽比、任意时间方向，仍以最短边 $L$ 计。对[面对角热迹](../cylinder/heat.md#四面对角周期)，以周期参数 $k,l,b$ 的最小值代替 $L$ 也成立。这里去掉了[有序热迹小量](../cylinder/heat.md)对分量数的限制，但未同时得到该文的两层全固定估计。

## 一　小正场下的远端

以下先用长宽比有界的环面，$\sqrt L\le hV,\ h\le h_0\le1$。设 $Y$ 为一个横向单位坐标，$K_h(x)=\mu(Y_0Y_x)$，$|x|$ 用周期最大距离。则
$$
       T_h(R):=h^2\sum_{|x|\ge R}|x|^2 K_h(x)
              \le C\exp[-c\log^2(2+\sqrt h R)] .                     \tag{2}
$$
说明如何在同一有限周期上使用[位移尾递推](../../continuity/displacement.md)和[全部分量数的输运](../../continuity/warm.md#足够快的位移尾)。这一步需要同时控制场和尺寸，不能直接传递固定场热力学极限的估计。

* 初值 $T_h(0)\le C$ 用[局部 Ward 式 (5) 后的平方](../../continuity/predict-ward.md#二真自旋截面上的旋转)。取 $f_x$ 分别为每个方向第一非零频率的正弦、余弦，合并得 $h^2\sum_x(1-\cos(2\pi x_j/L_j))K_h(x)\le C/L_j^2$。故得所求。该平方恒等式对任意实 $f$ 都成立。预测的正号与容量界是同文 (1)、(5) 的有限图原式。
* 取实半径 $1\le R\le L/32$，置 $F=h\sum_{Q_{R/8}}Y_i$，$W_R(S)=\|\mu(F\mid s_S)\|_2^2$，$V_h(R)=R^{-1}W_R(\{|x|\ge2R/3\})$。用 $B(s)$ 记在上述环面、场和半径中 $\sqrt h R\ge s$ 时 $T_h(R),V_h(R)$ 的共同上确界。容量界给 $B(0)\le C$。设 $s=\sqrt h R$ 充分大，$B_-=B(s/256)$。当 $S\subset\{|x|\ge R/4\}$，用小立方体覆盖和同号预测，同[递推 (2)](../../continuity/displacement.md#两个量)得 $W_R(S)\le C R B_-$。各个小半径仍在所用范围。
* 将 $T,Y$ 旋转 $45$ 度，保留其余分量，给定平面半径和两色的绝对值，剩余为两套独立的 Ising 符号。[符号协方差 (3)](torus.md)两次适用，因为每套的条件参数都不读另一套符号。故[截面导数估计](../../continuity/scalar-variance/mass.md#二速度与截面导数)中的全部符号尾一致成立。在 $S$ 满足 $\{|x|\ge 2R/3\}\subset S\subset\{|x|\ge R/4\}$ 时，取 $G=F$ 或 $G=h\sum_{3R/4\le|x|\le3R}Y_x$。若 $R>L/64$，第二种 $G$ 改为 $h\sum_{|x|\ge3R/4}Y_x$，上确界仍至多 $CR^3$，与截面仍相距至少 $R/12-2$。该选择也覆盖绕过周期缝的位移。
* 对这两种 $G$，按[有限图输运 (3)–(4)](../../continuity/scalar-variance/transport.md)，速度 $w_i$ 在距截面 $2R^{1/8}$ 内满足
$$
       0\le w_i\le1,\qquad
       \mu w_i^2\le C h\sum_{j\in\operatorname{supp}G}K_h(i-j)
                    \le C s^{-2} B_- .
$$
  第一条二矩界用[变半径处理 (4)](../../continuity/warm.md#足够快的位移尾)，只用符号条件均值的单点上界。各截面的内区在一个无卷绕窗内，[多尺度随机截面](../../continuity/scalar-variance/mass.md#三多尺度随机截面)的阈值规则、计数和方差增量都可原样使用。远离该窗的导数按距离求和，每层点数至多为距离平方的常数倍。

于是[同一个截面配两个源 (3)](../../continuity/displacement.md#同一个截面配两个源)的两式成立。具体说，每级 $l=1,2,\ldots$ 取二次幂至 $R^{1/8}$，截面配对的系数至多 $C\min(s^{-1}\sqrt{B_-},e^{-c l^{1/4}})$，相应方差增量平方根之和的截面平均至多 $C l^C R(\sqrt{B_-}+e^{-cR^{1/4}})$。截尾余项至多 $C e^{-cR^{1/32}}$。以 $\log^8(2+s)$ 分开求和，得
$$
       V_h(R)+h^2\sum_{R\le |x|\le D_R}|x|^2 K_h(x)
         \le C\frac{\log^C(2+s)}s B(s/256)+Ce^{-c\log^2(2+s)} .
$$
$D_R=2R$，但在 $R>L/64$ 时取为环面直径。后一情形中 $|x|\le CR$，每个位移仍被至少 $cR^3$ 对点读到。将半径逐次加倍到最后一档，恰好覆盖所有剩余位移。按[闭合递推](../../continuity/displacement.md#闭合递推)得 (2)，大于 $L/32$ 的半径用 $T_h(L/32)$ 即可，常数可依赖长宽比上界。

## 二　从远端到有场压强

任取固定 $0<\epsilon<1$ 和 $h_1=L^{-2+\epsilon}$，则对任意 $P<\infty$，在 $h\in[h_1,2h_1]$ 上，$a$ 为偶数时有
$$
                    H_\Lambda(h)\le C_{P,\epsilon} L^{-P}.          \tag{3}
$$
事实上由[两层亲和度 (1)](../../continuity/heat-cost.md#一不需要控制绕数的热迹上界)，左端至多为相隔 $a/2$ 两层的互信息，该步只用转移核对称且逐点正。设两层为 $A,B$，对充分大的 $L$，
$$
       I(s_A;s_B)\le C\sum_{i\in A,j\in B}
                             \sum_{u\sim i,v\sim j}K_h(u-v).
$$
用互信息链式法则，逐对点用[条件密度交比 (3)](../../continuity/noisy-path.md#两个点的条件密度)，条件中只给出已读的真实自旋。原有的共同场在插值的混合导数中不变，改变两端的场差范数和仍至多 $24\beta$。按[有场标记路的平均](../../continuity/predict-ward.md#一任意共同的观测集)，邻点间的条件标记核平均至多为 $K_h$，因为只保留了避开已读点及两端的路。所有位移至少 $cL$，(2) 付得起任意固定多项式因子，证明 (3)。

设 $p_L(h)$ 为有场周期立方体每点压强。对偶数 $L$，沿三方向依次加倍时每一步的压强差均非负，且至多为加倍前该方向的 $H_\Lambda(h)/V$。这是因为扣去同一首值后热迹随时间递减且非负。中间的环面都有最短边 $L$，因而
$$
      0\le f_L(h):=p_L(h)-p_{2L}(h)\le C_{P,\epsilon} L^{-P}
                          \qquad(h_1\le h\le 2h_1).                  \tag{4}
$$

## 三　只对两尺寸之差撤场

令 $h_2=L^{-5/2}$。由[纵向响应 (1)](longitudinal.md)，对 $h_2\le h\le 2h_1$ 有
$$
                      |f_L''(h)|\le C h^{\gamma-1} .
$$
由 (4) 的中值定理，在 $[h_1,2h_1]$ 某处 $|f_L'|\le C_P L^{-P}$。积分二次，得 $f_L(h_2)\le C h_1^{1+\gamma}+C_P L^{-P}$。从 $h_2$ 到零用 $|f_L'|\le2$。选 $0<\epsilon<2\gamma/(1+\gamma)$，即得
$$
     0\le p_L-p_{2L}\le C L^{-2-\alpha},
       \qquad 0<\alpha\le\min\{1/2,(2-\epsilon)(1+\gamma)-2\}.
$$
先在偶数边长上逐次加倍求和，再由周期压强对每条边长不增传至所有尺寸。对任意周期长方体，沿时间送到无穷所得每点压强仍至少为体压强，故 $H_\Lambda\le V(p_L-p_\infty)$。斜周期用[双盖和单调性](../cylinder/heat.md#四面对角周期)即可。这证明 (1)。
