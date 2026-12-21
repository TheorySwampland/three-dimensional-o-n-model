# 正曲率的必要概率只需付精度倍率的负幂

**研究稿，待复核。** 继续使用[弱场曲率](curvature.md)的条件。记磁窗尺度以上的精度倍率为 $H$，即所考察区间的上端点为 $H/X_R$。

## 结论

在该文 (2) 的条件下，设
$$
             \Gamma_R=o(H),\qquad H=R^{o(1)},\qquad
             \Gamma_R=A_R^4\log^{3/2}(2+R) .
$$
只在 $\liminf_R \log H/\log\Gamma_R>4$ 时陈述非平凡的正曲率结论。存在确定的 $T_R/X_R\le t_R\le H/X_R$，$T_R\to\infty$，使
$$
 \boxed{\quad
 \Pr\!\left\{
    t_R\|C_{t_R}(Y_{t_R})\|_{\rm op}
          \ge \frac43\left(1-\frac{\log\Gamma_R}{\log H}\right)-o(1),
    \quad
    \|\sqrt{t_R}\,Y_{t_R}\|_\infty\le C\sqrt{t_R\log R}
        \right\}\ge \tfrac12 H^{-7}.
 \quad}                                                             \tag{1}
$$
这里 $C_t$ 是以原始自旋为单位的后验协方差。因而对 $\log\Gamma_R=o(\log H)$，报告对数密度出现至少 $1/3-o(1)$ 正曲率的概率至少是 $R^{-o(1)}$。对 $A_R\lesssim(\log R)^d$，取 $H=(\log R)^p$，$p>4(4d+3/2)$，正曲率可以取固定正数，概率下界为 $\tfrac12(\log R)^{-7p}$。这比[原检验 (3)](../posterior/excess.md)中的 $R^{-5}$ 更大。仍未得到与 $R$ 无关的概率下界。

## 对增长精度保留多项式费用

先只要求 $X_r/X_R\lesssim(r/R)^{3/2}$ 于全部 $r\le R$。对固定的观测长方体取向量 $U_D=S/\sqrt{X_R}$，$A=\mathbb E U_D U_D^{\mathsf T}$。记 $d(s)$ 为 $\sqrt s\,U_D+Z$ 的报告律相对于同协方差高斯律的熵。$A$ 的算子范数有一致上界。由[整盒熵证明](../posterior/entropy.md)中保留层宽的常数，对每个 $T\ge1$ 有
$$
                d(T)\lesssim T^{13/3},\qquad T d'(T)\lesssim T^{13/3}.
                                                                    \tag{2}
$$
以下说明幂次，不用任何高斯极限假设。

在 $0\le s\le 2T$ 取层宽 $l=c T^{-2}$，$c$ 固定充分小，由[单层 Hermite 展开](../mirror/interval.md#一层的条件密度)可取次数比至多 $1/2$。若 $R<1/l$，直接用 $d(s)\le(s/2)\operatorname{Tr} A\lesssim T R^{3/2}\lesssim T^4$。否则在每个时间周期 $l$ 中随机平移删除比例 $\delta\in(0,1/2]$，各保留层与前面所用真自旋面的间隙至少 $b=\max(\delta l,1/R)$。

在[薄层平方和 (4)](../mirror/layer.md#最短点对的额外因子)取未来插入次数零。这次对单点圈和跨面二圈在时间方向求和，避免逐条支付最坏的跨面核。以格距 $1/R$、积分权 $R^{-3}$，$k$ 是该文的归一二点核，$D_j$ 为一层，$\theta$ 为前一张真自旋面的反射。则
$$
 \begin{aligned}
  \int_{D_j} k(x-\theta x)\,dx
           &\lesssim\int_b^{b+2l} t^{-3/2}\,dt+b^{-3/2}/R
                  \lesssim b^{-1/2},\\
  \int_{D_j^2} k(x-\theta y)^2\,dx\,dy
           &\lesssim l .
 \end{aligned}
$$
第二行在两个时间 $t,u$ 固定时用 $k(z)^2\lesssim |z|^{-3}$ 对横向位移求和，至多 $C/(t+u)$。再对两个离散时间求和，按 $R(t+u)$ 分组，每组至多 $R(t+u)$ 对，至多 $C Rl$ 组，故有该界。若第一层的参考面很远，可把时间向下平移，按最小间隙取上界。

因此在每个报告点已付 $C\sqrt l$ 后，单点圈和跨面二圈只须分别再付 $C(bl)^{-1/2},C$。按个数的阶乘求和，至多付 $\exp(C(bl)^{-1/2})$。指定最近点对所在的至多两个分支可仍用原粗界。两根在不同分支时，最后的距离限制只损失至多两个根的体积因子。两根同在长圈时，短弧至多涉及四条边。故这些额外费用至多为 $C l^{-C}b^{-C}$，不影响次数比，取对数后可吸收。指定这两个分支至多多付次数的固定次多项式，也可预先减小 $c$ 吸收。按[有间隙的熵 (10)–(11)](../posterior/entropy.md#有间隙的报告熵)，每层平方密度积分的对数至多 $C(bl)^{-1/2}$，共 $O(1/l)$ 层，故删去间隙后熵至多 $C l^{-2}\delta^{-1/2}$。

再用同文[局部精度比较 (6)](../posterior/entropy.md#局部的熵导数比较)。在其证明中，$\Pi$ 是删去的周期间隙上的坐标投影，只须支付 $\|\Pi H_\tau\Pi\|\le\|\Pi A\Pi\|$。按向内增长，固定时间层的归一核行和至多 $C/R$，由 $k(z)\lesssim\max(|z|,1/R)^{-3/2}$ 在横向求和即可。在所有 $R\ge1/l$ 上，将周期取为 $m=\lfloor lR\rfloor$ 个格点时间，删去 $\lfloor\delta m\rfloor$ 层，使用整数随机平移。每点被删概率至多 $\delta$，被删层数至多 $C\delta R$。若无层被删，照样在周期边界分层。保留层与前面各层的间距至少 $(1+\lfloor\delta m\rfloor)/R\gtrsim b$，即使 $\delta m<1$ 也成立。故以上分层估计只改变常数，且 $\|\Pi A\Pi\|\lesssim\delta$。对局部精度比较取平移平均，得到
$$
           d(s)\le C T^4\delta^{-1/2}
                         +C T(1+T\delta)^2\delta\,d'(s).
$$
若 $d(s)\ge 4 C T^{13/3}$，取 $\delta=(2 C T^4/d(s))^2\le T^{-2/3}/4$。则 $1+T\delta\lesssim T^{1/3}$，故 $d'(s)\gtrsim T^{-29/3} d(s)^3$。因 $d$ 不减，从 $T$ 到 $2T$ 积分 $d^{-2}$ 的导数，若在 $T$ 已越过门槛，则 $d(T)^{-2}\gtrsim T^{-26/3}$。这给出第一式。对 $T\le s\le2T$，由同文 (5) 和 $\|(I+TA)^{-1}(I+sA)\|\le2$ 有 $d'(T)\le4d'(s)$，积分即得第二式。

## 高于高斯阈值的平方积分

对同一向量取连续报告 $sU_D+W_s$。记后验协方差为 $\mathcal C_s$，线性预测的协方差为 $H_s=(I+sA)^{-1}A$，后验均值与线性预测之差为 $r_s$。在给定的 $s$，$s\mathcal C_s$ 与 $t C_t$ 同律，$t=s/X_R$。由[连续创新公式 (5) 的证明](../posterior/prediction.md#后验估计)，$(I+sA)r_s$ 是从零出发的鞅，创新系数为 $(I+sA)(\mathcal C_s-H_s)$。故对 $r_s$ 用 Itô 公式，记创新布朗运动为 $\widetilde W_s$，
$$
 dr_s=(\mathcal C_s-H_s)\,d\widetilde W_s-H_s r_s\,ds,\qquad
 2d''(s)=\mathbb E\|\mathcal C_s-H_s\|_{\rm HS}^2
                         -2\mathbb E(r_s^{\mathsf T}H_s r_s).
$$
这里用 $2d'(s)=\mathbb E\|r_s\|^2$，信号有界，固定有限维时上述导数与积分均成立。因 $s H_s\preceq I$，
$$
 \begin{aligned}
 \int_0^T\mathbb E[(s\|\mathcal C_s\|_{\rm op}-1)_+^2]\,\frac{ds}s
 &\le\int_0^T s\,\mathbb E\|\mathcal C_s-H_s\|_{\rm HS}^2 ds\\
 &\le 2T d'(T)+2d(T)\lesssim T^{13/3}.
 \end{aligned}                                                       \tag{3}
$$
这里先减去高斯上界，避免支付高斯模型自身的全部协方差平方和。

## 代回观测方差

采用[厚壳读数 (1)](curvature.md#更弱精度的厚壳)对 $H/X_R$ 构造的同一个 $V$。用归一精度 $s$ 写 $q(s)=\mathbb E\,\operatorname{Var}(V\mid sU_D+W_s)$。有
$$
            q(T_R)\gtrsim1,\qquad
            q(H)\lesssim(\Gamma_R/H)^{4/3}.
$$
令 $K(s)$ 为 $s\|\mathcal C_s\|_{\rm op}$ 上尾概率 $H^{-7}$ 的分位数与一的最大值。记 $E_s$ 为超过 $K(s)$ 的事件，$\Pr(E_s)\le H^{-7}$。仍由创新公式和条件 Cauchy–Schwarz，
$$
       -q'(s)\le \frac{K(s)}s q(s)+
           \frac{B^2}s\,\mathbb E\!\left[
           \mathbf1_{E_s}(s\|\mathcal C_s\|_{\rm op}-1)_+\right].
$$
$B$ 为 $|V|$ 的一致上界。由 (3)，第二项在 $[T_R,H]$ 的积分至多
$$
              C (H^{-7}\log H)^{1/2}H^{13/6}
                       =o((\Gamma_R/H)^{4/3}).
$$
这里 $\Gamma_R^{4/3}\gtrsim\log^2 R$，足以吸收 $\sqrt{\log H}$。因此积分上述微分不等式得到
$$
     \int_{T_R}^H K(s)\,\frac{ds}s
                   \ge \tfrac43\log(H/\Gamma_R)-C .
$$
区间对数长度至多 $\log H$。选到达到平均下界减 $o(1)$ 的 $s$，则 $K(s)>1$，可把阈值再下调趋零的正量得到至少 $H^{-7}$ 的概率。由 $H=R^{o(1)}$，控制高斯噪声最大值只需去掉 $o(H^{-7})$ 的概率，得到 (1)。
