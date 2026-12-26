# 全图降维后的活动磁窗和分歧簇体积

**有限图推导，待复核。** 使用[逐路降维](line.md)，此处不把两端整块提前压缩。正因为保留了全部格点，可以对**补充记录读完后**才出现的活动方向取任意磁窗。即使观测区任意大，仍有以下与零场相同的指数矩上盖。

## 取终图中的两个样本

有限零场自由 XY，按[真实白噪声](turn.md)先给任意逐点精度的二维报告 $Y$。再按给定 $Y$ 后的图做[保均值降维](line.md)，记全部记录为 $\mathcal F$。选定的实连续读数可依赖 $Y$。令 $\pi$ 是终图，$x_i$ 为其活动实坐标，已知处填零。取任意事前固定的非负权 $f$，令
$$
       V(f)=E_0\left(\sum_i f_i s_i^1\right)^2,\qquad
       M_\pi(w)=\pi \exp\sum_i w_i x_i .
$$
则对 $t\ge0$，
$$
 \boxed{\quad
  E\sup_{|w_i|\le t f_i}\sqrt{M_\pi(w)M_\pi(-w)}
             \le E_0\exp\left(t\sum_i f_i s_i^1\right)
             \le e^{t^2 V(f)/2}.
   \quad}                                                         \tag{1}
$$
$E$ 平均全部记录。对 $V(f)>0$ 及 $u\ge0$，有
$$
 \begin{aligned}
   \Pr\left\{\sup_{|w_i|\le f_i}
       \operatorname{Var}_\pi\left(\sum_i w_i x_i\right)>u V(f)\right\}
         &\le 2e^{-u/4},\\
   \Pr\left\{\sum_i f_i|\operatorname{Cov}_\pi(L,x_i)|
                   >\sqrt{u V(f)\operatorname{Var}_\pi(L)}\right\}
         &\le 2e^{-u/4}.
 \end{aligned}                                                    \tag{2}
$$
第二行可在同一事件外同时用于所有终图函数 $L$。若权是实际物理向量 $v_i$ 且 $|v_i|\le f_i$，取 $w_i=v_i\cdot e_i$ 即可。

确实，给定 $\mathcal F$ 对 (1) 左边用[有限的相反实场 (1)](../separated/finite.md#结论)，在一维符号图中把 $r_i$ 吸入端权和边。所得上界逐项是任意多条指定路的正测度 $\Pi^\pi$，每个标号另付 $t f_i$。用[全部指定路的支配 (1)](turn.md#含代价的正测度)平均，放弃额外代价，得到普通零场 XY 的同一组路。在该图沿一根实轴加非负源时，全部标记两两互接，故整个和就是 (1) 中间的磁矩母函数。最后用[零场 Wick](../../os/cluster.md#分量不等式)。这里没有把协方差核的乘积当成同图多路。

第一行 (2) 可用[相反平移的方差下界](../separated/maximum.md#自适应的线性读数)。给定 $\pi$ 取两个独立样本，记差为 $x-x'$。对 $|w_i|\le f_i$，
$$
   M_\pi(tw)M_\pi(-tw)=\pi^{\otimes2}\cosh(t w\cdot(x-x'))
            \ge \cosh\left(t\sqrt{2\operatorname{Var}_\pi(w\cdot x)}\right).
$$
用 (1) 及 $t=\sqrt{u/(2V(f))}$ 即得界。第二行在看到 $L$ 后取协方差的符号，再作 Cauchy。

## 真正的分歧簇

在上述两份独立样本中，令 $\mathcal C$ 是所有分歧点上的 FK 簇族。在该点集上耦合为两倍终图的符号耦合，场消失，不固定端号。对每个 $C\in\mathcal C$ 写
$$
         V_C(f)=\sum_{i\in C} f_i r_i,\qquad
         W_C(v)=\sum_{i\in C} r_i(v_i\cdot e_i).
$$
则
$$
   \boxed{\quad
       E\exp\left(t\sqrt{\sum_{C\in\mathcal C}V_C(f)^2}\right)
                              \le 2 e^{t^2 V(f)/2} .
      \quad}                                                       \tag{3}
$$
事实上设 $Z=f\cdot(x-x')$。[分歧簇的公平独立号](../../continuity/scalar-phase/transmission.md#共同背景和非负信号)给 $Z=2\sum_C\eta_C V_C(f)$。由 Cauchy 和 (1)，
$$
    E e^{t Z/2}
        \le E\sqrt{M_\pi(tf) M_\pi(-tf)}
        \le e^{t^2 V(f)/2}.
$$
在给定簇及记录后用 $\cosh$ 对自变量平方的凸性，得 $E\cosh(t\sqrt{\sum_C V_C(f)^2})\le e^{t^2V(f)/2}$。由 $e^z\le2\cosh z$ 即得 (3)。

对任何**事前固定**的向量表 $v$，另有
$$
     2 E\sum_C W_C(v)^2
            = E\operatorname{Var}_\pi\left(\sum_i v_i\cdot s_i\right)
            \le\sum_i |v_i|^2/\lambda_i ,
                                                                  \tag{4}
$$
$\lambda_i$ 是 $Y_i$ 的逐点精度，$0/0=0$。第一式仍用两份差。第二式只需用真实白噪声的无偏线性估计，补充记录只会降低平均预测误差。若 $\lambda_i\ge\lambda$ 于 $f$ 的支撑，两根物理轴相加得
$$
        E\sum_C\left|\sum_{i\in C} f_i r_i e_i\right|^2
                   \le \lambda^{-1}\sum_i f_i^2 .                 \tag{5}
$$
(3) 对正质量本身有效，(5) 对有向和有效，在强观测区给出另一个尺度。特别，在一只格盒内有正体积而方向处在同一开半平面的分歧簇，可以用 (5) 直接上界其出现概率，方向可依簇选择。具体若 $\sum_{i\in C}f_i r_i\ge u$ 且在该窗 $C$ 上 $e_i\cdot v_C\ge\delta$ 对某个单位 $v_C$ 成立，则出现至少一枚这样的簇的概率至多 $\sum f_i^2/(\lambda u^2\delta^2)$。

## 贴面反例的贯穿

仍取[贴面预测](../tilt/step.md)的 W、(P) 失败及格距子列，$D_0$ 可用稍小盒内逐点的完整白噪声。令 $X=X_{s,a}$，$Z=X_{s+h,a}$。$X,Z$ 是固定有限角表上的连续函数，可取有限窗口条件积分版本。先给上述白噪声及壳中的任意固定总精度逐点报告，在**全图**以 $X$ 作保均值目标。此时
$$
      E\operatorname{Var}_\pi(X)\ge c,\qquad
      E\pi\big[(X-Z)^2\big]\le C h .                               \tag{6}
$$
这是[以真实预测为目标](relay.md#两头压缩)所用的原始两项界。全格上的局部应用可在每个固定格距取足够大的有限自由耗尽盒。所有测试的支撑有限，$Y$ 的预测二阶范数用同一有限维似然积分传递，或由原自旋有限边缘密度的一致收敛传递。故下述概率结论可以直接读作耗尽图的下极限，不需在无限图构造终局。

设 $\mathcal C_*$ 是同时碰到这两张最外一格的分歧簇。则对充分小 $h$ 有
$$
        \Pr(\mathcal C_*\ne\varnothing)\ \ge\ c'>0 .              \tag{7}
$$
而且给定两样本的共同点与共同号、分歧点集及其 FK 开闭，$X-X'$ 在均方意义下可用**只读 $\mathcal C_*$ 的簇号**的函数逼近，平均平方误差至多 $Ch$。确实两样本差相对于簇号的反号为奇。$X-X'$ 和 $Z-Z'$ 分别只用碰到各自表面的号，两个独立符号空间的条件投影相乘即只保留共同号。由 (6)，两函数的均方距离至多 $4Ch$。投到外侧用到的号上，前者即变成共同号函数，故误差不大于此。共同号为空时这个投影为零。用 $E|X-X'|^2\ge2c$ 及 $|X-X'|\le2$ 即得 (7)。

这与[压缩端后的单根号](relay.md)是两种补充记录。全图版本保留了原来的磁窗指数矩，贯穿只需正概率，尚未把 (7) 中的簇质量下估到足以直接使用 (5) 的尺度。
