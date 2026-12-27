# 旋转不变的单点扰动

**S64，固定共形聚点上的推导，待复核。** 接[单点导数的对偶](dual.md)、[标量端项](../rayleigh/endpoint.md#在原四形式上的取值)和[准确项](../operator/period.md)。对偶测试若在球心旋转下不变，则一类准确项自动消失，剩余一类恰检测一枚移位伸缩导数。公式对一般加法一形式也成立。最后区分对梯度的测试和对一切一形式的测试。

## 四个分量

在欧氏单位球 $B$ 取
$$
      \rho(y)=\tfrac12(1-|y|^2),\qquad
      X_0(y)=\frac{1+|y|^2}{1-|y|^2},\qquad
      X_i(y)=\frac{y_i}{\rho(y)} .
$$
用[保球群的约定](green.md#约定与输入)。$X$ 把 $B$ 送到标准双曲面，$X(hy)=hX(y)$，$h\in H$。取 $b_y\in H$ 将 $0$ 送到 $y$。用 $U$ 表真场保测表示，用 $V_h$ 表它在加法一形式 $A=(A_y)$ 上诱导的作用，
$$
        (V_h A)_{hy}=c_h(y)^{\Delta-3}U_h A_y ,
$$
其中 $c_h$ 为欧氏长度倍率。此式也用于不一定保球、但保持所用紧支在球内的小运动。加法梯度 $\delta$ 满足 $V_h\delta F=\delta U_h F$。一形式两分量对应磁场的两种内部颜色，以下的旋转均指空间旋转，和内部分量无关。

取 $\varphi\in L^{p'}$ 为两色真场变量，$K=SO(3)$ 旋转不变，$1<p<\infty$，$1/p+1/p'=1$。在紧支于 $B$ 的 $L^p$ 一形式上定义
$$
 \begin{aligned}
      v_\varphi(y)&=\rho(y)^{-\Delta} U_{b_y}\varphi ,\\
      J_a^\varphi(A)&=E\int_B X_a(y)\,v_\varphi(y)\cdot A_y\,dy ,
                       \qquad 0\le a\le 3,\\
      I^\varphi(A)&=E\int_B v_\varphi(y)\cdot A_y\,dy .
 \end{aligned}
$$
这里 $b_y$ 不影响结果，因其自由度为右乘 $K$。对固定紧支每个泛函均由 $\|\varphi\|_{p'}\int\|A_y\|_p dy$ 控制，只多付离边界距离倒数的固定幂。
把球变到[赤道平图](../rayleigh/endpoint.md#检测常数等于一枚赤道值)，有
$$
 \boxed{\qquad
      \lambda_{-1-\Delta,\varphi}(F)
            =(J_0^\varphi-J_3^\varphi)(\delta F),\qquad
      J_a^\varphi(V_h A)=\sum_b h_{ab}J_b^\varphi(A)
                              \quad(h\in H).
       \qquad}                                                       \tag{1}
$$
第一式中 $\varphi$ 表两张图经保测换元认同后的同一变量。确实半空间高度 $\eta=(X_0-X_3)^{-1}$，图变换长度倍率 $c=\eta/\rho$。半空间相似群 $V(w,\eta)$ 在原图是允许的 $b_y$，从对偶配对换回球图时，体积与梯度系数给 $c^\Delta$。因而总系数为 $c^\Delta\eta^{-1-\Delta}=(X_0-X_3)\rho^{-\Delta}$。第二式由
$$
       c_h(y)^\Delta U_h^{-1}v_\varphi(hy)=v_\varphi(y)
$$
直接换元即得，其中用了 $\rho(hy)=c_h(y)\rho(y)$。

## 横向导数

写 $\dot V_L$ 为作用于一形式的生成元，$L$ 仍为作用于真场读数的生成元。取 $L_0=-D,\ L_i=(P_i+K_i)/2$，这里的 $D$ 为单位球图中以球心为中心的伸缩。对紧支于 $B$ 的光滑一形式有
$$
 \boxed{\quad
        \sum_{a=0}^3 J_a^\varphi(\dot V_{L_a} A)
               = I^{(D+3-\Delta)\varphi}(A).
          \quad}                                                     \tag{2}
$$
只须 $A_y$ 为真场群作用的光滑向量并关于 $y$ 光滑，所用导数在紧集上一致有 $L^p$ 界。右侧可按弱导数读，即把作用在 $\varphi$ 上的 $D$ 移给 $U_{b_y}^{-1} A_y$ 并变号。

先取光滑的 $\varphi$。左边在 $H$ 下不变。事实上
$\operatorname{Ad}_{h^{-1}}L_a=\sum_b (h^{-1})_{ba}L_b$，将 $A$ 换成 $V_h A$ 后，(1) 的矩阵 $h$ 与这里的逆矩阵缩并。若 $\ell_a(y)$ 为 $L_a$ 在原图上的速度，左边作用于 $A$ 的密度是
$$
   \sum_a\left(\ell_a\cdot\nabla_y+
               \frac{\Delta}{3}\operatorname{div}\ell_a-L_a\right)
                                      (X_a v_\varphi)(y).
$$
这是将 $J_a^\varphi(V_{\exp(tL_a)}A)$ 换元到 $A_y$ 后求导。由不变性，该密度在 $0$ 的值唯一决定全域，按 $c_h(y)^\Delta U_h^{-1}$ 逆变换即可。在 $0$，$\ell_0=-y$ 给 $2^\Delta(D-\Delta)\varphi$。对每个 $i$，$X_i(0)=0$，$\ell_i(0)=e_i/2$，$\nabla X_i(0)=2e_i$，贡献为 $2^\Delta\varphi$。合并得 (2)。再把 $\varphi$ 沿群光滑化并在 $K$ 平均，按左边与右边弱导数的连续性取极限。

## 准确项的两种来源

写相对四形式 $\gamma$ 的保球三次部分为标准向量 $(f_0,f_i)$，即
$$
        f_0=-\gamma(B_1,B_2,B_3,L_0),\qquad
        f_i=\gamma(B_1,B_2,B_3,L_i),\qquad
        g=f_0-\sum_i B_i f_i .
$$
由 $g$ 的旋转不变性，$(J_i^\varphi(\delta g))_i$ 是转动不变三向量，故为零。由 (1) 有
$$
   \lambda_{-1-\Delta,\varphi}(g)
              =J_0^\varphi(\delta f_0)-\sum_i J_i^\varphi(\delta f_i).
                                                                    \tag{3}
$$
若 $\gamma=d\beta$，则
$$
     \boxed{\quad \lambda_{-1-\Delta,\varphi}(g(d\beta))
          =I^{(D+3-\Delta)\varphi}(\delta b),
          \qquad b=\beta(B_1,B_2,B_3).\quad}                         \tag{4}
$$
确实，$\beta$ 的保球二次部分按[三次扭曲的行记号](green.md#解最高次)写成 $(b_{i0},b_{ij})$。其贡献
$$
        f_0=\sum_i (B_i b_{i0}+b_{ii}),\qquad
        f_j=\sum_i B_i b_{ij}+b_{j0}
$$
代入 (3) 后，由 $J_0^\varphi\dot V_{B_i}=J_i^\varphi$ 和
$J_j^\varphi\dot V_{B_i}=\delta_{ij}J_0^\varphi$ 逐项消掉。$\beta$ 的保球三次部分给 $f_0=L_0 b,\ f_i=-L_i b$，由 (2) 得 (4)。其余部分不产生所用四槽。对任意三形式，可先用[相对投影 (1)](../rayleigh/motion.md#三形式的相对投影)换为相对三形式。全部计算只需有限次群微分与紧旋转，无须把加法扰动本身积分成保测流。

## 一形式的测试范围

若把 (4) 的右边从梯度扩大到每一份内球一形式，即
$$
         I^{(D+\kappa)\varphi}(A)=0,\qquad \kappa=3-\Delta ,           \tag{5}
$$
对 $A_y$ 具有光滑内球读数系数、紧支于 $B$ 的任意光滑一形式成立，则等价于
$$
   E[\varphi\, U_{\exp(-tD)}F]
                  = e^{-\kappa t} E[\varphi F],
      \qquad t\ge0,\quad F\text{ 为球内光滑紧支读数}.              \tag{6}
$$
这里光滑紧支读数可取真场群光滑向量且由严格内球决定，(5) 中各系数共用一个严格内球。取 $A_y$ 为固定的 $F$ 乘任一内部基向量与趋向 $0$ 处点质量的磨光核，由 (2) 右端的弱导数公式和连续性得
$E[\varphi\,D F]=\kappa E[\varphi F]$。逐一用缩小后的 $F$，积分得到 (6)。反过来在 $t=0$ 求导，再把 $F$ 换成 $U_{b_y}^{-1}A_y$ 的每一分量即可。其支撑仍在严格内球，因为 $b_y$ 保球。此处 (6) 未给 $t<0$ 时越过球壁的关系，所以不能直接用等距群推出 $\varphi$ 为零。

(4) 本身只给关于 $\delta b$ 的测试。若假设它对全部相对三形式为零，旋转平均可去掉 $b$ 的旋转不变限制，因为右边是旋转标量。然而从所有梯度到 (5) 仍须另外的逼近，尤其需要控制相应逼近的群导数代价。对于只给任意负幂误差的估计，不能直接以定性稠密性代替这一步。
