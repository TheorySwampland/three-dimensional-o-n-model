# 按额外颜色连续删除时的小圈鞅

**研究推导，待复核。** [分色公式](spectrum.md#任一固定分色都恢复同一标量)给出另一个充分条件，只检验强度参数稍小于 $\kappa=N/2$ 时移走一枚圈的均方改变量。这里的删除先给每枚圈独立均匀标号，其速率与占用大小无关。

## 有限图的鞅

用[无色真空](tiny.md)的 $v_i,\ell,\kappa,c,U_c$，给每枚圈独立选 $\sigma_\gamma$ 均匀于 $[0,\kappa]$。从 $t=0$ 起把 $\sigma_\gamma\le t$ 的圈连同全部读数依序披露，余下的各点总表为
$$
           a_t=\mathbf1-\sum_{\sigma_\gamma\le t}T^\gamma .
$$
写 $r=\kappa-t$，$\mathcal F_t$ 只含已经披露的资料。用 $B_r(a)$ 表强度参数为 $r$ 的径向配分。即先给裸圈乘充分大的共同指数衰减 $e^{-s\cdot T}$，总表取密度再乘 $e^{s\cdot a}$；只用同一 $r$ 下的比值。记
$$
 \begin{aligned}
      \mu_{r,a}(dT)&=r\frac{B_r(a-T)}{B_r(a)}\,d\mathcal L(T),\\
      g_{r,c}(a)&=\int \ell(T)e^{-c\ell(T)}d\mu_{r,a}(T),\\
      D_{r,c}(a)&=\int
                   |g_{r,c}(a-T)-g_{r,c}(a)|^2 d\mu_{r,a}(T).
 \end{aligned}
$$
在 $0\le t<\kappa$ 有
$$
 \boxed{\qquad
      H_t=\frac{g_{\kappa-t,c}(a_t)}{\kappa-t}
        \quad\text{是鞅},\qquad
      \operatorname{Var}H_t
           =\int_0^t\frac{\mathbb E D_{\kappa-s,c}(a_s)}
                               {(\kappa-s)^3}\,ds .
                 \qquad}                                          \tag{1}
$$
确实给定 $\mathcal F_s$ 时余表是强度参数 $\kappa-s$ 的真空在总表 $a_s$ 下的条件律，各标号在余下区间独立均匀。这是[逐点 Gamma 补量](../insert/sample.md#真空圈的大小)的分色形式。故时刻 $t>s$ 剩下的 $\ell e^{-c\ell}$ 总量给定 $\mathcal F_s$ 的均值为 $(\kappa-t)H_s$，得鞅性。$H_0$ 确定，任一 $[0,t]$ 上 $H_s\le(\sum_i v_i)/(\kappa-t)$，故平方可积。

这里列出小零步圈的处理。固定有限图和 $t<\kappa$，$a_t$ 逐点几乎处处严格正，由零步 Gamma 余量即可。在正表和正参数的紧集上，$B_r,g_{r,c}$ 对参数和表均连续可微。可直接在正表内将
$$
      \det(\operatorname{diag}u-J/2)^{-r}
           =\prod_i u_i^{-r}
              \exp\!\left(
                  r\sum_{k\ge1}\frac1k
                     \operatorname{tr}[(\operatorname{diag}(u)^{-1}J/2)^k]
                   \right)
$$
按 $1/u_i$ 展开并逐项反演 Laplace 变换。$u_i^{-r-n_i}$ 换成 $a_i^{r+n_i-1}/\Gamma(r+n_i)$，各剩余系数在 $r$ 的复紧集上至多按总次数指数增长，由 $1/u_i$ 的一个固定小多圆盘即知。对 $B_r g_{r,c}$ 还乘 $r\operatorname{tr}[(\operatorname{diag}(u+cv)-J/2)^{-1}\operatorname{diag}v]$，同样有小多圆盘。由阶乘分母及在正参数附近的局部解析性即可逐项微分。$a_s$ 在 $[0,t]$ 有限变差，故 $H_s$ 亦然，二次变差只有各跳跃的平方和。

给定过去的跳跃补偿测度为
$$
        \frac{ds}{\kappa-s}\,\mu_{\kappa-s,a_{s-}}(dT).
$$
可先对确定区间 $(s_0,s_1]$ 及其左端可测的非负圈测试验证。左端条件下，该区间各圈的均值按剩余标号的均匀性为 $(s_1-s_0)\mu_{\kappa-s_0,a_{s_0}}/(\kappa-s_0)$，上式积分再取条件均值也恰为此式，理由同鞅性。按单调类得到一般可预测测试，可先截到总长度下界为正。每个跳跃对 $H$ 的改变量为 $[g_{r,c}(a_{s-}-T)-g_{r,c}(a_{s-})]/r$。平方求和即得 (1)，没有额外的连续鞅项。

## 原强度处已经发散

仅在初始表就有
$$
      \boxed{\qquad
        D_{\kappa,c}(\mathbf1) I_c
                     \ge \left(\operatorname{Var}^{\circ} U_c-I_c\right)^2.
        \qquad}                                                     \tag{2}
$$
按[异圈恒等式 (5)](tiny.md#有限图的正谱)，右侧平方内等于
$$
      \int\ell(T)e^{-c\ell(T)}
                 [g_{\kappa,c}(\mathbf1-T)-g_{\kappa,c}(\mathbf1)]
                        \,d\mu_{\kappa,\mathbf1}(T).
$$
用 Cauchy 即得。故[牛顿平台试验](spectrum.md#参考谱与单圈量)要求对充分大的 $c$，
$$
              \liminf_R D_{\kappa,c}(\mathbf1)\gtrsim \sqrt c .
$$
这里只要求一次删圈前后的**确定均值**之差。没有把方差或两个独立重抽样本放在圈积分内。

## 靠近初始时刻的集中

同一平台上让 $t=t(c)\downarrow0$ 且 $t\sqrt c\to\infty$。则
$$
      \boxed{\qquad
           \lim_{c\to\infty}\lim_R \mathbb E|H_t-H_0|^2
                                   = V/\kappa^2>0 .
           \qquad}                                                  \tag{3}
$$
这里及下文若中间极限无先验存在性，内层取上极限或下极限，结论相同。确实把已披露部分看作第一组，$p=t/\kappa$。按[分色式 (3)](spectrum.md#任一固定分色都恢复同一标量)，剩余的 $\ell e^{-c\ell}$ 总量 $U_c^B$ 满足
$$
         \mathbb E\operatorname{Var}(U_c^B\mid a_t)
                 \le (1-p) I_c/p.
$$
更直接地，$U_c^B/(1-p)$ 与 $U_c$ 的二阶距离至多 $\sqrt{p I_c/(1-p)}$。结合上式和 (2) 所引的速率，得到
$\|\kappa H_t-U_c\|_2\to0$。于是由 $H_0=\mathbb E U_c/\kappa$ 及[小圈方差 (2)](tiny.md#同一份总时间的两个读数)得到 (3)。

这还给出有界阶数的检验。若某个固定 $t_0\in(0,\kappa)$、$p>1$ 满足
$$
      \sup_{c\ge1}\limsup_R
         \int_0^{t_0}\big[\mathbb E D_{\kappa-s,c}(a_s)\big]^p ds
                                 <\infty ,
$$
则按 (1) 和 Hölder，(3) 左侧为零，排除这一分支。实际只须对某列 $c\to\infty$ 及满足上述速度的 $t(c)$ 把 (1) 的右侧压到小于 $V/\kappa^2$ 的统一水平。
