# 闭锥边界的三阶导数与普通桥预测

**研究推导，待复核。** 先在有限图证明对角上纵横差的微分界，再把[整盒似然正矩](../next/seams.md)用于有一枚真格点根的预测。最后得到临界格点上**不停止**的普通桥预测在原律中的强二阶收敛。它的尺度是单点普通磁振幅的平方根，尚未拿到带一访分母的强二阶收敛。

## 重复一个边界方向

给[实锥](../../../continuity/last-axis.md#锥方向的实-rayleigh-比较)的任一有限图。记一根无源轴为 $X$，一根实场轴为 $Y$，可将各实轴一起乘同一正数。对 $Y$ 允许任意实场 $b$ 和逐点非正二次项，权可依赖其余实轴但满足所引锥定理。所有微分保持二次项不变。写
$$
 K_{ij}=\langle X_i X_j\rangle,\quad
 L_{ij}=\operatorname{Cov}(Y_i,Y_j),\quad m_i=\langle Y_i\rangle,\qquad
 D_i=K_{ii}-L_{ii}\ge0,\qquad \partial_j=\partial_{b_j} .
$$
这里要求 $X$ 整体反号不变。则
$$
 \boxed{\quad |\partial_j D_i|\le2\sqrt{D_i}\,K_{ij}.\quad}           \tag{1}
$$
更一般地，把 $X_i,Y_i$ 换成任意同一非负窗 $X_f,Y_f$，$K_{ij}$ 换成 $K_{fj}$，仍成立。甚至对任何 $k\ge2$，记
$C_k(f)=\operatorname{cum}_k(Y_f-\mathrm i X_f)$，累积量不取复共轭，则
$$
        |\partial_j C_k(f)|\le k! D_f^{(k-1)/2}K_{fj}.                \tag{2}
$$
当 $k=2$ 时 $C_2(f)=-D_f$。因而 $\sqrt{D_f}$ 沿任一变场曲线的增量绝对值至多 $\int\sum_j K_{fj}|db_j|$，在零点处先用 $\sqrt{D_f+\epsilon}$ 即可。

证明在实稳定逼近多项式上进行。取实基点处非零的多项式 $P$，闭锥方向 $a,c$，只看两变量的限制 $P(s,t)$，先取开锥后取极限。函数
$$
                H(s)=\partial_t\log P(s,0)
$$
在上半平面虚部非正，因关于 $t$ 的根都在闭下半平面。$\partial_t$ 在该方向只作一次。故 $H$ 的实极点皆简单，留数 $w_\alpha\ge0$，并且多项式部分只可能是 $A-Bs$，$B\ge0$。这些由在极点附近或无穷远取不同幅角即知。极点属于 $P(s,0)$ 的实根。从而
$$
 \begin{aligned}
   -H'(0)&=B+\sum_\alpha w_\alpha/\alpha^2,\\
   |H^{(k)}(0)|&\le k!\left(-\partial_s^2\log P(0,0)\right)^{(k-1)/2}
                                    (-H'(0)).
 \end{aligned}
$$
因为 $-\partial_s^2\log P(0,0)$ 是所有实根倒平方按重数之和，控制每个 $1/\alpha^2$，无根也成立。取极限得配分上的同一估计。令 $a$ 插入 $Y_f-\mathrm i X_f$，$c$ 分别插入 $Y_j-\mathrm i X_j$ 与 $-Y_j-\mathrm i X_j$。两次的 $-H'(0)$ 分别为 $K_{fj}-L_{fj}$ 和 $K_{fj}+L_{fj}$。导数相减再除二即为所求，证明 (1)、(2)。

## 变差与最大矩

现在从零场铁磁单位球面出发，用独立布朗噪声读 $Y$，只在确定点集 $D$ 上取单位速率。$K,L,D_i$ 改为当前后验。令
$$
        A_i(t)=\int_0^t\sum_{j\in D}K_{ij}(s)^2\,ds .
$$
$D_i$ 的漂移为 $\sum_{j\in D}L_{ij}^2$，因为它等于两项条件期望的差加 $m_i^2$。由 (1)、$|L|\le K$ 和[创新公式](../next/maximum.md#随着读数停止各点的观测)，
$$
     0\le \operatorname{drift}D_i\le A_i',\quad
     d[D_i]\le4D_i\,dA_i,\qquad d[m_i]\le dA_i .                      \tag{3}
$$
于是任意有界停时 $\tau$ 及 $p\ge2$ 有
$$
  \mathbb E\sup_{t\le\tau}(|m_i(t)|+\sqrt{D_i(t)})^p
                         \le C_p\,\mathbb E A_i(\tau)^{p/2}.           \tag{4}
$$
确实初始二者为零，对 $D_i$ 的鞅部分用 Burkholder–Davis–Gundy，$p/2$ 阶最大矩至多 $C_p\mathbb E[(\sup D_i)^{p/4} A_i(\tau)^{p/4}]$，用 Young 吸收。对 $m_i$ 直接用鞅平方函数即可。可预测速率时给 $A_i'$ 的各项乘对应速率，证明不变。固定格盒读数的有限周期极限也成立，可直接在极限态上对有限个坐标写后验积分，再从周期近似逐份传递 (1)。

若 $N\ge3$ 且还有一根空轴，记任一普通桥在其一端的预测为
$$
               y_{ih}(t)=\frac{\widehat{X_i X_h Y_i}}{K_{ih}(t)},
                       \qquad h\ge0 .
$$
在分母为零处取 $m_i$。由[同点预测 (4)](../../replica/tilt.md#一根标记腿下的同点预测)，整个 $|y_{ih}|$ 同时受 $|m_i|+\sqrt{D_i}$ 上控。故 (4) 控制报告之后再选的任意非负另端，包括单点；它不要求 $K_{ih}$ 的负矩。

## 三维整盒，行平方和的高于一次的幂

取[偶周期磁化率端点和选态](README.md)，$N\ge3$，沿[补缝稿](../next/seams.md)的 $1<\kappa<3/2$ 可积二荷纪录，$n=R^3$，$g=g_R$。改回 $X,Y,Z$ 带 $\sqrt2$，$D'$ 为包含 $D$ 的固定宏观大盒。对 $Y/\sqrt{ng}$ 在 $D$ 上读单位速率，记
$$
        B(t)=K(t)/(ng)\ \text{在 }D'\text{ 上},\qquad
        J_i(t)=n\sum_{j\in D'} B_{ij}(t)^2 .
$$
$m_i,D_i,K_{ij}$ 仍用带 $\sqrt2$ 的单位。对每个固定 $T>0$，存在 $\eta_T>0$ 使
$$
 \boxed{\qquad
   \sup_{i\in D'}\mathbb E\sup_{t\le T}
       \left[J_i(t)+\frac{|m_i(t)|^2+D_i(t)}g\right]^{1+\eta_T}
                  \le C_T .\qquad}                                  \tag{5}
$$
这里不用 W。与[行的对数矩](../../replica/root.md#用行的对数矩控制大值)相比，增加对角差，且把所有固定对数幂换为一个正幂。

在再扩大固定倍的大盒中将 $Y$ 读满。以同一大盒作 $B$ 的行列集。由[补缝 (1)](../next/seams.md#临界格点的结论)及[另一轴的 Hermite 测试](../next/stopped.md#用补缝给出完全不停止的小正幂)，有
$\mathbb E\exp(c\sup_{t\le T}\|B(t)\|_{\rm HS})\le C_T$，此步仅用真报告密度的正矩。首值 $J_i(0)$ 有界，因 $2\kappa<3$。由[行的漂移和变差](../../replica/root.md#用行的对数矩控制大值)，
$$
   \operatorname{drift}J_i\le 2\|B\|_{\rm op}J_i,\qquad
                    d[J_i]/dt\le 8\|B\|_{\rm op}J_i^2 .
$$
取 $\tau$ 为 $\|B\|_{\rm HS}$ 首次达到 $L$ 的时间与 $T$ 的较小者，则 $\mathbb E J_i(\tau)^2\le C e^{C_T L}$。平均末时各行，对 $x\ge2$，
$$
 \frac1n\sum_i \mathbb E[J_i(T)\mathbf1_{J_i(T)>x}]
   \le \mathbb E[\|B(T)\|_{\rm HS}^2\mathbf1_{\tau<T}]
                     + C e^{C_T L}/x
     \le C e^{-c'L}+C e^{C_T L}/x .
$$
取 $L$ 为充分大的常数加充分小的正数乘 $\log x$，尾积分给某个 $1+\eta_T$ 阶矩。把 $D,D'$ 和根一起平移所有 $|a|_\infty\le R$，大盒同时覆盖这些平移。每次小盒末时的行都是扩大盒对应行取子列后的条件期望，故用凸性后再作平移平均即给该行的末时估计。行向量是鞅，Doob 给整个过程。最后 (3) 中用原单位的 $K$ 时要把 $dA_i/dt$ 改成 $\sum_{j\in D}K_{ij}^2/(ng)\le g J_i$。用 (4) 得 (5)。

## 固定倍率上普通桥预测的强收敛

再取[停时稿](../next/stopped.md#设定及结论)的 W、磁链子列、分离磁窗和记号。写 $r_i(t)=K_{if}(t)$，$y_i(t)=y_{if}(t)$，$q=b_R/g_R$，$\alpha$ 为[磁链系数](../../tensor/apply.md#结论)。磁窗对原单位自旋的实际权是 $f_{\rm mac}(j/R)/(n\sqrt g)$。以 $\pi_i$ 表报告历史按 $r_i(T)/r_i^0$ 偏置。存在 $\epsilon_T>0$ 使
$$
 \boxed{\begin{aligned}
  &\sup_i \mathbb E\sup_{t\le T}
       \left|\frac{y_i(t)-\alpha q m_i^{\rm lin}(t)}{\sqrt g}
                            \right|^{2+\epsilon_T}\to0,\\
  &\sup_i \mathbb E\sup_{t\le T}
       \left|\frac{\widehat{X_i X_fY_i}
                        -\alpha q r_i(t)m_i^{\rm lin}(t)}{g}
                            \right|^{1+\epsilon_T}\to0,\\
  &\sup_i \mathbb E_{\pi_i}\sup_{t\le T}
       \left|\frac{y_i(t)-\alpha q m_i^{\rm lin}(t)}{\sqrt g}
                            \right|^{1+\epsilon_T}\to0 .
 \end{aligned}}                                                      \tag{6}
$$
根限于 $D$。确实 $r_i^0\asymp\sqrt g$，由[逐根二阶收敛](../../replica/root.md#结论)及 Doob 得 $\sup_{t\le T}|r_i(t)/r_i^0-1|\to0$ 依概率成立。另一方面，
$$
       \frac{y_i(t)}{\sqrt g}
        =\frac{I_i^0}{(r_i^0)^2}\,
           \frac{r_i^0}{r_i(t)}\frac{r_i^0}{\sqrt g}\,U_i(t).
$$
[三点校准](../../saturation/newton/match.md#固定阶系数的二阶收敛)给第一因子为 $\alpha q+o(q)$，$q=O(1)$。由[整程预测 (2)、(5)](../next/stopped.md)，$U_i-c_i$ 的上确界依概率趋零，$c_i=m_i^{\rm lin}/r_i^0$ 有任意固定阶最大矩。故首行绝对值在时间上一致依概率趋零。由 (4)、(5) 和同点预测，上确界有 $2+2\eta_T$ 阶一致矩。另外 $r_i^2/g\le C J_i$，由 Cauchy 即得。对首行先插值，后二行用 Hölder，必要时减小 $\epsilon_T$。

在 $q$ 有正下界时，(6) 第二行分母也可改为 $b_R$。若 $q\to0$ 则使用 $g$ 有损失。尤其 (6) 首行的概率律是原报告律。换为普通桥偏置后，该论证只给第三行的指数，还不能以此代替带一访分母的均方费用。
