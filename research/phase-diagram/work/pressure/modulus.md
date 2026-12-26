# 用可变观测盒控制端点两侧

研究推导，待复核。三维最近邻，$N\ge3$，记号用[倒数界](envelope.md)。取 $3/2<\rho<3$，用[任意盒](../fieldpower/cell.md)的 $\theta_r$ 及 $a_r=X_r/r^3$。写
$$
     A(t)=M_{\beta_*}(t),\qquad
     q(v)=\min\left\{1,\inf_{r\ge1}\left(\theta_r+
                                       \frac{v}{\sqrt{a_r}}\right)\right\},
     \qquad
     q_t=\min\big\{\Theta(t),q(A(t)\log(2/t))\big\}.
$$
$q(Cv)\le C q(v)$ 对 $C\ge1$ 成立。$\Theta$ 仍取外腿首次使用的固定常数。

## 局部连续模

当 $|\beta-\beta_*|,|\alpha-\beta_*|\le t\ll1$，$0<h\le t$，
$$
 \boxed{\begin{aligned}
    A(t)&\ge c t^{5/11}/q_t,\\
    S_h(\beta)&\ge c t^{-6/11}/q_t,\\
    |f(\beta)^{11/6}-f(\alpha)^{11/6}|
                         &\le C|\beta-\alpha|q_t^{11/6}.
 \end{aligned}}                                                     \tag{1}
$$
其中 $f=1/S$。当 $N=3,4$ 还有
$$
             |f(\beta)-f(\alpha)|\le C|\beta-\alpha|q_t .           \tag{2}
$$
此外仅在首行可将 $q_t$ 换为 $q(\int_0^t A(u)\,du/u)$。

先按[任意盒 (1)](../fieldpower/cell.md#结论)及[外腿原式](../fieldpower/outer.md)在 $\beta_*$ 估计全部 $0<h\le t$ 的 $c_2(h)/M(h)^2\le Cq_t$。在[倒数界的场积分](envelope.md#全分量的局部界)中先从任意正场起积分，送体积极限后再降至零。具体地，有限周期上 $s=S_{h,L}$ 满足
$$
       0\le\partial_h s^{-11/5}\le C h^{1/5}
                      \big(c_2(h)/M(h)^2\big)^{11/5}.
$$
右端括号有有限体积统一常数界，故可直接支配收敛。$S_{0+}(\beta_*)=\infty$ 给 (1) 首行。在场 $t$ 用[邻温对数比较](../disorder/thermal.md#第一项和可和处的邻域)再以 $S_h\ge S_t$ 得次行，这不要求邻温无磁化。

对最后一行，先限制到零场可和开集。固定其中一点，充分大周期上的同号比在 $h\downarrow0$ 处取值后上极限至多 $Cq_t$，因可和必有 $m_*=0$。应用[零场热导数 (1)](../disorder/slope.md#结论)及 $N=3,4$ 的[倾斜投影](../fieldpower/thermal.md#证明)，得到有限图相应倒数幂的绝对导数上极限至多为 $C q_t^{11/6}$ 及 $C q_t$。在可和区间积分，由同号比的一致常数界用反 Fatou。由[原局部连续模](envelope.md#全分量的局部界)可传给可和分支的端点。在发散集上函数恒为零，所比较的两点若中间遇到该集，只需从两端各积分到最近零点。这没有预设发散集连通。

## 只用临界数据的取值

令 $U(t)$ 为下式唯一正解
$$
             U q(U\log(2/t))=t^{5/11}.
$$
$q$ 是正半轴上的正连续不减函数，因它是仿射函数的下确界且 $a_r$ 有界，故解存在唯一。由 (1)，
$$
        \boxed{\qquad
            A(t)\gtrsim U(t),\qquad
                       S_h(\beta)\gtrsim U(t)/t.
             \qquad}                                               \tag{3}
$$
次式仍用正场对数比较。这样 (1) 的 $q_t$ 若只用于两端点下界，无需另外估计实际的 $A(t)$。

例如固定 $\eta,\sigma>0$，若所有充分大的 $r$ 满足
$$
                  \theta_r\lesssim r^{-\eta},\qquad
                    a_r\gtrsim r^{-2\sigma},
$$
则令 $r$ 约为 $v^{-1/(\eta+\sigma)}$ 得
$$
       A(t)\gtrsim
          t^{\frac5{11}\frac{\sigma+\eta}{\sigma+2\eta}}
                       \log(2/t)^{-\eta/(\sigma+2\eta)}.
$$
$\sigma=1$ 的输入无条件成立。这里仍需就各分量数给出 $\theta_r$ 的衰减，不由盒平均的增长单独断言它。
