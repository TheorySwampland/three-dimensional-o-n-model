# 全轴删圈留在镜面一侧时的密度

**研究推导，待复核。** 三维最近邻单位球面，固定有限 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$、W 和可积二荷的牛顿纪录，故 $G(x)=|x|^{-1}$，$\alpha=1/\sqrt2$，$K_0=0$。先送偶周期热力学极限，再沿纪录送格距。取定一张坐标镜面 $\Sigma$，反射为 $\Theta$，两个开半空间记为 $H_+,H_-$。格点取最近的整格面，并同时用其周期对面。$v\ge0$ 光滑紧支在 $H_+$ 内，距镜面严格为正。用[全轴实际删圈](../saturation/loop/process.md)运行到剂量一，格点势为 $v(i/R)/m_R$，允许将任何**固定**剂量并入 $v$。记 $D$ 为全部删除历史，$q_D$ 为扣完后的平方半径表，$\mathcal A$ 为每枚被删圈都严格留在正侧的事件，触到任一张面就判作失败。$\xi$ 表两张面上的真实自旋。

## 结论

有非负密度 $W_R(\xi)$，使对任意只读负侧和镜面的自旋函数 $F$，
$$
       \mathbb E_D[\mathbf1_\mathcal A\langle F\rangle_{q_D}]
                         =\langle F W_R(\xi)\rangle .
                                                                    \tag{1}
$$
对 $0\le J(D)\le1$ 同样有 $0\le W_{R,J}\le W_R$，在左侧再乘 $J(D)$。有
$$
           \|W_{R,J}\|_2^2\le\mathbb E_D[\mathbf1_\mathcal A J(D)].
                                                                    \tag{2}
$$
右侧不含自旋测试。尤其任一归一化后在负侧有共同反射范数界的读数均可对留侧历史使用，代价至多为右端平方根乘该反射范数。

令 $\mathbf X$ 为各轴独立、单轴协方差 $G$ 的磁高斯场。记
$$
    K=\alpha G,\quad K^+=\alpha G^{H_+},\quad
    A=\sqrt v K^+\sqrt v,\qquad
    M=\sqrt\alpha\,\mathbb E[\mathbf X|_{H_+}\mid\mathbf X|_\Sigma] ,
$$
$G^{H_+}$ 为正半空间的 Dirichlet 核。则 $W_R$ 在二阶范数下由镜面普通磁场逼近，精确极限为
$$
     \boxed{\qquad
        W=\exp\left(-\frac12\sum_{a=1}^N
          \langle\sqrt v M_a,(I+A)^{-1}\sqrt v M_a\rangle_{L^2}\right).
           \qquad}                                                  \tag{3}
$$
即用有限个平面磁窗的实多项式 $P_j$ 在极限中逼近 $W$ 时，
$$
               \lim_{j\to\infty}\limsup_R
                  \|W_R-P_j(\mathbf X_R|_\Sigma)\|_2=0 .
                                                                    \tag{4}
$$
$P_j$ 内的格点平面磁窗采用[平面单位](../radiallaw/align.md#整面磁预测)。特别地 $\mathbb P_D(\mathcal A)\to p(v):=\mathbb E W>0$，以 $W/p(v)$ 倾斜后，负半空间和镜面上的普通磁场为协方差
$$
              G_v=G-\alpha G\sqrt v(I+\alpha\sqrt v G\sqrt v)^{-1}
                                                      \sqrt v G
$$
的各色独立高斯场。这一节只给整份留侧事件的密度逼近，任意附加历史筛选仍只使用 (2)。

## 有限图上的反射平方

写 $\kappa=N/2$，$\ell_v(T)=\sum_i v(i/R)T_i/m_R$，$B(q)=Z(q)\prod_i q_i^{\kappa-1}$。负半径或零半径边界按[删圈核](../exceptional/history.md#指定已删除的圈)处理。若不保留跳跃时刻，每批 $d$ 枚被删圈的权为
$$
       \frac1{d!}\prod_{\gamma=1}^d
           \big[\kappa(1-e^{-\ell_v(T^\gamma)})\mathcal L(dT^\gamma)\big]
                 \ e^{-\ell_v(q_D)}\,\frac{B(q_D)}{B(\mathbf1)} .
                                                                    \tag{5}
$$
这里 $\mathcal L$ 可保留整枚裸圈步列，$T^\gamma$ 记其未定标时间，$q_D=\mathbf1-\sum T^\gamma$。若保留时刻，在每枚圈处将 $1-e^{-\ell}$ 写成
$\int_0^1 \ell e^{-s\ell}\,ds$，再按时刻排序读取 $J$。这是全历史等待因子与配分消去的直接写法。

在 $\mathcal A$ 上，(5) 中所有改动都在严格正侧。将最后的 $B$ 比值改成正侧给定镜面 $\xi$ 后的同一比值，边界相接的边计入正侧，径向幂也只留正侧。限制 $\mathcal A$ 再乘 $J$，对全部圈积分求和，即定义 $W_{R,J}(\xi)$。两侧给定镜面独立，故 (1) 成立。取 $J=1$ 记为 $W_R$。

设 $v'=\Theta v$ 为精确格点反射，$\mathcal A_2$ 表势 $v+v'$ 下每枚被删圈严格在正侧或严格在负侧。将两个镜像的受限历史乘在一起，按给定 $\xi$ 拼回原图，有
$$
 \begin{aligned}
     \langle W_R^2\rangle &=\mathbb P_{v+v'}(\mathcal A_2),\\
     \langle W_{R,J}^2\rangle
          &=\mathbb E_{v+v'}[
                  \mathbf1_{\mathcal A_2} J(D_+)J(\Theta D_-)] .
 \end{aligned}                                                       \tag{6}
$$
确实圈分属两侧，两个等待因子也恰好合并。由原图[无色圈表的独立保留](../cascade/tiny.md#直接用实际删圈后的余量)，可先用 $v$ 单独标出每枚圈，再独立用 $v'$ 标记，取两批的并，时刻用较早者。在 $\mathcal A_2$ 上被 $v$ 标出的恰是 $D_+$，故 (6) 第二行不超过 (2) 的右侧。

## 未加权时的留侧概率

在格点原图抽取全部无色真空圈，仍用 $\tau$ 表每枚圈按 $m_R$ 定标的空间时间。用 $C$ 表该圈实走触到镜面，包含周期对面。对 $b=v,v'$ 分别有
$$
        \lim_R\mathbb E\sum_\gamma\tau_\gamma(b)\mathbf1_{C_\gamma}
            =\kappa\int \tau(b)\mathbf1_C\,d\mathcal L_*
            =\kappa\int b(x)K(x,\Theta x)\,dx .                     \tag{7}
$$
右侧 $\mathcal L_*$ 是势核 $K$ 的无根布朗圈，$C$ 是触到 $\Sigma$。最后一式在 $b$ 处开根，用自由核与相应半空间 Dirichlet 核之差，镜像公式即得。

说明左侧的上界。以 $b=v$ 为例，按[根闭迹的实心盒估计 (3)](../plateau/hit.md#预测的方向)，其中观测集换成两张整格镜面。其有限图证明仅用给定观测自旋以后的真实协方差界。给定镜面后的单点磁预测在 $L^2$ 中由平面磁窗逼近，因预测平方精确等于镜像二点，而极限由[泊松平面窗](../radiallaw/align.md#整面磁预测)达到，平移放缩即可。对同一点的无迹二阶张量，其条件期望同样有共同二阶界，且可先作体积平滑再预测，因为反射平方始终有严格正间隙。于是原文的[二荷反射计算](../plateau/hit.md#二荷只在反射后平滑)仍成立。固定平面磁窗用负侧的薄体积磁窗逼近，误差由二点估计及普通磁矩控制。代入 $h(x)=G(x,\Theta x)$，根处命中概率除以 $b_R$ 的上极限至多是 $\kappa K(x,\Theta x)$。以上在 $v$ 的紧支上一致。按[实际开根](../plateau/hit.md#从开根回到真空表)，以 $v(i/R)/m_R$ 对各根求和即得上界。

反向，对 $v$ 的对侧选非负光滑紧支窗 $w_l^-$，递增至在整个负半空间严格为正的函数，$v'$ 的对侧取反射 $w_l^+$。在 (7) 对 $b=v$ 将 $\mathbf1_C$ 换成
$$
                          1-e^{-l\tau(w_l^-)}.
$$
有 $\tau(v)>0$ 时这只会减小。此时按[二访真空表](../saturation/loop/palm.md#指定真空表)得格距极限正是所作相同替换后的右侧。再令 $l\to\infty$，参考圈若触面必在两侧都有正时间，对开根布朗桥可由首达面后即穿面得到。由此证明 (7)，也证明以 $\tau(v)$ 为权时，格点硬命中与这份软读数的总差在迭代极限中消失。对 $v'$ 同理。

对 $b=v$ 或 $v+v'$，按给定原图全部无色圈的保留公式，无删除圈触面之概率为
$$
 \mathbb E\exp\left(-\sum_\gamma \tau_\gamma(b)\mathbf1_{C_\gamma}\right)
      \longrightarrow
      p_*(b):=\exp\left(
          -\kappa\int (1-e^{-\tau(b)})\mathbf1_C\,d\mathcal L_*
                   \right) .                                        \tag{8}
$$
在双势时将 $\tau(b)$ 拆成两项，各自用上面的软读数，误差由 (7) 控制。固定 $l$ 后，被求和项至多为共同大窗读数平方乘 $l$，由[无色圈占用表](../saturation/loop/soup.md#去掉两枚标记的权)及二访小值尾即得参考极限。具体可先取大窗读数超过 $\epsilon$ 的全部圈，再送 $\epsilon\downarrow0$。最后送 $l\to\infty$ 并用 Poisson 公式。这给出 (6) 的真空值极限 $p_*(v+v')$ 和 $\mathbb P_v(\mathcal A)$ 的极限 $p_*(v)$，两者严格为正，因 (7) 有限。

## 保留普通磁场

单势 $v$ 时，用 $L_D$ 表全部实际删除圈的定标时间之和，$F$ 为任意固定体积磁窗的多项式。由[全轴删圈极限 (2)](../saturation/loop/process.md#结论)得
$$
 \lim_R \mathbb E_D[e^{-l L_D(w_l^-)}\langle F\rangle_{q_D}]
                =\mathbb E_*e^{-l L_*(w_l^-)}\,\mathcal G_v(F),
$$
其中 $L_*$ 为参考删除圈总时间，$\mathcal G_v$ 表协方差 $G_v$ 的磁高斯律。右侧的第一因子随 $l\to\infty$ 趋于 $p_*(v)$，因为参考被删圈按强度 $\kappa(1-e^{-\tau(v)})\mathcal L_*$ 抽取，碰面必进入负侧。左侧的指数至少为 $\mathbf1_\mathcal A$，无磁窗时两者均值在迭代极限相等。以末图磁高矩及 Cauchy，故
$$
           \lim_R\mathbb E_D[
                        \mathbf1_\mathcal A\langle F\rangle_{q_D}]
                                   =p_*(v)\mathcal G_v(F).           \tag{9}
$$
对负侧体积磁窗，左侧可按 (1) 改写为 $\langle F W_R\rangle$。在这份改写中可用镜面磁窗。先以薄的负侧体积窗逼近，原图二阶误差由平面预测所用的普通二点及高矩趋零，$W_R$ 有 (2) 的共同界。参考侧由 $0\preceq G_v\preceq G$ 也可作同样逼近。

## 高斯计算与二阶取等

对 $b=v$ 或 $v+v'$，将两侧 Dirichlet 核的直和记为 $K^\circ$，已含 $\alpha$。令
$$
       A_b=\sqrt b K^\circ\sqrt b,\qquad
       R_b=\sqrt b(K-K^\circ)\sqrt b .
$$
$A_b$ 非负且为 Hilbert–Schmidt 算子，$R_b$ 是两侧共同泊松预测乘 $\sqrt b$ 后的协方差，迹为 $\int b(x)K(x,\Theta x)\,dx$，有限。于是
$$
       p_*(b)
           =\det\!\left(I+R_b^{1/2}(I+A_b)^{-1}R_b^{1/2}\right)^{-\kappa}.
                                                                    \tag{10}
$$
证明时将 $b$ 换成 $t b$。在 (8) 的对数上对 $t$ 求导并除以 $-\kappa$，在圈的一枚 $b$ 时间上开根。带势 $t b$ 的首触面路径与未触面路径相减的方法给出
$$
 \begin{aligned}
   \int \tau(b)e^{-t\tau(b)}\mathbf1_C\,d\mathcal L_*
           &=\operatorname{tr}\big[
              (A_b+R_b)(I+t(A_b+R_b))^{-1}
                         -A_b(I+tA_b)^{-1}\big].
 \end{aligned}
$$
具体地，带势的自由预解式和避面预解式分别来自布朗运动按实际时间加权和同一运动在面上杀死。只读两核之差在对角的积分，差核在支撑上连续。以
$$
       (I+t(A_b+R_b))^{-1}R_b(I+tA_b)^{-1}
$$
表示它可知差是迹类的，且由算子单调性非负。连续性也可由两份无势核之差在支撑上的连续性，以及各核对位置的行在该紧区上的 $L^2$ 连续性和预解式恒等式得到。对角的布朗解释可先从非对角取极限，首次命中面时任一另端到面仍有固定正距，故由强 Markov 性及无势核上界成立。最后，这一迹就是
$\det(I+t R_b^{1/2}(I+tA_b)^{-1}R_b^{1/2})$
的对数导数。可先在有限维压缩上核实，再用 $R_b$ 的迹范数和 $A_b$ 的算子范数逼近。由零点初值即得 (10)。

对一根磁轴，$\sqrt v M_a$ 是 $L^2$ 中协方差 $R_v$ 的高斯元。故 (10) 给出 $\mathbb E W=p_*(v)$。双势时两份镜像的 Dirichlet 块相同，预测在两个镜像位置取值也相同，因此给出 $\mathbb E W^2=p_*(v+v')$。对负侧或镜面上的任意有限族观测，按 (3) 倾斜后仍各色独立高斯，均值零。原场与 $\sqrt v M$ 的交叉协方差为 $\sqrt\alpha G\sqrt v$，故其协方差需扣
$$
                \alpha G\sqrt v(I+A_v+R_v)^{-1}\sqrt v G ,
$$
即得 $G_v$。这些高斯积分均可先在 $\sqrt v M$ 的有限维投影上完成，再用二阶收敛及 $0<W\le1$ 取限。

于是 (9) 的平面磁窗多项式版本给出与 $W$ 的全部相应内积。另一方面 (6)、(8)、(10) 给出平方范数也取等。镜面磁窗的多项式在该高斯空间稠密，展开差的平方即得 (4)。
