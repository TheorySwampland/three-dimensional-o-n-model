# 真标记和末端报告同时出现时的反向热流

**概率推导，待复核。** 用[单色热核及加权梯度界 C70](../column/heat.md)，给出另一个方向的同阶估计。允许每个标记同时读取真实样本和最终报告。标记放在条件平均里面，覆盖在信号及噪声上作带号插入的情形。下文另给近乎必然的后验事件放到平均外的判据。

## 坏路径在条件平均内

取 $X_t=S+B_{u+t}$，$0\le t\le T$，其中 $u,T>0$，$B$ 是标准 Brownian 运动，独立于真样本 $\xi$，$S$ 由 $\xi$ 给出。$Y$ 由 $X_T$ 及末端私有数生成。取最大度数为 $d_0$ 的图，指定 $N_0\ge1$ 个起点。对每条含 $l$ 个不同顶点的简单路 $\pi$，取一种颜色 $I$，只在 $i\in I$ 放坏标记 $b_i\in\{0,1\}$。可放宽到每个 $l$ 有至多 $N_0 d_0^l$ 个备选的 $l$ 点集。$H$ 表存在 $l\ge m$ 及其一份候选，有至少 $\gamma l$ 个本色坏点，$\gamma>0$ 固定。

设 $\tau=T/2$。各 $b_i$ 在给 $\mathcal A=\sigma(\xi,(X_s)_{s\le\tau})$ 后相互独立，记 $a_i=E[b_i\mid\mathcal A]$。例如各读自己的真资料和互不相交的末端高斯块及其私有数。设各 $i$ 有不交的高斯坐标组 $D_i$。在 $\tau<t<T$，给每个 $i$ 一组资料 $\mathcal F_{i,t}$，满足

* 包含 $X_{t,D_i^c}$，且全部本色 $a_j$、$j\ne i$ 在其中可读。
* 几乎处处 $E[a_i\mid\mathcal F_{i,t}]\le\eta$，并有
$$
       \operatorname{Var}(F(X_t)\mid\mathcal F_{i,t})
          \le C_P E[|\nabla_{D_i} F(X_t)|^2\mid\mathcal F_{i,t}]
$$
对每个光滑测试成立。$C_P$ 为任意有限的共同上界。

取 $\eta$ 充分小，只依 $d_0,\gamma$。则对每个 $1<p<\infty$，
$$
  \boxed{\quad
       \|E[g\mathbf1_H\mid Y]\|_p
                    \le C_p N_0^{1/p} e^{-c_p m}\|g\|_p ,
                  \qquad g\ \text{可由 }\mathcal A\text{ 读取}.
       \quad}                                                       \tag{1}
$$
常数可以依赖 $C_P,T$。若有固定种颜色，取一路上最多的一种并缩小 $\gamma$ 后求和。$\xi$ 可含真实输入的隐标签，也可以是两个不同格距之一。各侧使用共用高斯坐标和末端核，给定的资料中可含标签。

## 先在一半时间截断真标记

取固定 $0<\delta<1$，置 $\tilde b_i=\mathbf1_{\{a_i>\delta\}}$。令 $\tilde H$ 用 $\tilde b$ 及门槛 $\gamma/2$。给定 $\mathcal A$ 后，若 $H\setminus\tilde H$ 发生，则在某个候选中有 $\gamma l/2$ 个以上 $a_i\le\delta$ 的标记同时发生。故
$$
       \Pr(H\setminus\tilde H\mid\mathcal A)
                 \le N_0\sum_{l\ge m}(2d_0\delta^{\gamma/2})^l .
$$
先选 $\delta$ 使括号小于一。$g$ 在 $\mathcal A$ 已知，故 $H\setminus\tilde H$ 对 (1) 的费用直接由条件 Jensen 得到。以下对 $\tilde H$ 用 $|g|$ 给上界。新标记在 $\mathcal F_{i,t}$ 下的概率至多 $\eta/\delta$。若原标记本已在 $\mathcal A$ 可读，直接用原标记及原门槛，无需此次缩减。

## 反向条件均值

取 $q=p/(p-1)$，先用末端有界测试 $h(Y)$。令
$$
          f_t(x)=E[h(Y)\mid X_t=x] .
$$
在 $\tau\le t<T$，这是末端平均的普通反向热流，$\partial_t f_t=-\Delta f_t/2$，且 $E[h(Y)\mid\mathcal A]=f_\tau(X_\tau)$。对每个 $l$ 单独使用
$$
           Z=\sum_{\pi}\exp(\lambda\sum_{i\in I\cap\pi}\tilde b_i),
              \qquad w= Z^\sigma .
$$
空族不计。$w$ 在 $\mathcal A$ 可读，与 $t$ 无关。取 $\lambda$ 充分大，$\eta/\delta$ 充分小，即可对任意 $0<\sigma\le1$ 使用[C70 (6)](../column/heat.md#限制到高权部分)，
$$
 E[w F(X_t)^2]\le 2N_0^\sigma e^{\sigma\lambda\gamma l/4}
                       E F(X_t)^2+\frac{C}{l}E[w|\nabla F(X_t)|^2].
                                                                    \tag{2}
$$
该式只用给定 $\mathcal F_{i,t}$ 时的假设，故允许 $\tilde b_i$ 含真资料和 $\tau$ 时刻的私有噪声。

给定 $\mathcal A$ 后，剩余时间 $X_t$ 从 $X_\tau$ 作普通 Brownian 运动。取 $\phi(x)=(x^2+\epsilon)^{q/2}$，$\epsilon>0$。由变分常数公式或 Itô 公式，
$$
 \begin{split}
     L(t)&=E[w\phi(f_t(X_t))],\\
     L'(t)&=\tfrac12 E[w\phi''(f_t)|\nabla f_t|^2]
              \ge \frac{2(q-1)}q E[w|\nabla\sqrt{\phi(f_t)}|^2].
 \end{split}
$$
末项比较用 $\phi''(x)=q(x^2+\epsilon)^{q/2-2}(\epsilon+(q-1)x^2)$。在闭的短时间段上导数有界，随后可逐段逼近 $T$；末端测试无需连续。用 (2) 及条件 Jensen 得
$$
           L'(t)\ge c_q l\left(
              L(t)-2 N_0^\sigma e^{\sigma\lambda\gamma l/4}
                                            E\phi(h)\right).
$$
在 $T$ 以前任一时刻有 $L(t)\le N_0^\sigma e^{\sigma(\log d_0+\lambda)l}E\phi(h)$。由后向前积分，令 $\epsilon\downarrow0$，得到
$$
     E[w|f_\tau|^q]\le N_0^\sigma
       (e^{\sigma(\log d_0+\lambda)l-c_q l(T-\tau)}
                         +2 e^{\sigma\lambda\gamma l/4})\|h\|_q^q .
$$
在有一份本层 $\tilde H$ 见证时 $w\ge e^{\sigma\lambda\gamma l/2}$。取 $\sigma>0$ 充分小且 $\sigma/q\le1/p$，按 $l$ 求和后
$$
                   \|\mathbf1_{\tilde H} f_\tau\|_q
                             \le C_q N_0^{1/p}e^{-c'_q m}\|h\|_q .
$$
与 $|g|$ 配对得所需结论。原格条件 Poincaré 在固定物理块、信号模板平方和有界时，可按[C70 对本块信号的检验](../column/heat.md#单色报告)和[任意角下的平方指数矩](../aperture/resample.md#原格磁窗的验证)处理。逐盒小概率在本地标记同时读两色时仍需另证。

## 把坏概率移到条件平均以外时

令 $\pi(Y)=\Pr(H\mid Y)$，$G=E[g\mid Y]$，$q=p/(p-1)$。对任意 $0<\rho<1$，由 (1) 及在 $H^c$ 上的条件 Hölder，
$$
     \|G\mathbf1_{\{\pi\ge1-\rho\}}\|_p
         \le \big(C_p N_0^{1/p}e^{-c_p m}+\rho^{1/q}\big)\|g\|_p .
                                                                    \tag{3}
$$
若 $\pi$ 本身不接近一，还可保留这一步的矩损失。以 $p=2$ 为例，置 $D=\|g\|_2^2-\|G\|_2^2$，则
$$
        E[\pi |G|^2]\le D+
                         2 C_2 \sqrt{N_0} e^{-c_2 m}\|g\|_2^2.      \tag{4}
$$
事实上 $E[\pi |G|^2]=E[\mathbf1_H\bar G g]+
E[\mathbf1_H\bar G(G-g)]$。第一项用 (1) 和 Cauchy，第二项至多为左侧开根乘 $\sqrt D$，得 (4)。对一串嵌套降级可逐段用 (4)，只要每段的输入都是前一段的输出。即使每段的坏事件不同，$D$ 之和也只付一次原始二阶矩。此处每一段的指数系数仍依赖该段的热时间。

(1) 只用了实际真样本，故不自动控制在另一份实际律的末端表上重新抽取出的坏路径。对于此类混合后验，另有[有限字母的再抽比较 I48](../interior/ghost.md#先抽原样本再给同一报告重抽)，需要逐外角的局部概率比输入。对于普通的 $E[\pi|G|^2]$，(4) 也保留了 $D$，未给出无条件的指数小量。
