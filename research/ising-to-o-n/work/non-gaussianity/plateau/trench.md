# 负质量权重下单色磁块跨越有界环带的概率

**研究推导，待复核。** 本页只论原图的单色磁块极限。证明一份负质量权足以压低跨越概率。最后说明把它用于[合并轮廓](gather.md)的反向问题所缺的条件比较。

## 负质量与间隙

仍取三维最近邻单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$、W 及纯牛顿平台的可积纪录。取一根真实轴的磁场 $X$ 及其一色 FK 磁块的任一共同极限，按[一色符号](../reconnect/sign.md#两轴的独立符号)的单位，$G(x)=|x|^{-1}$，$\mathcal L=-\Delta/(4\pi)$。把每一枚非零正磁块测度记为 $c$，其独立符号为 $\sigma_c$，于是
$$
                  X(f)=\sum_c \sigma_c c(f).
$$
可同时保留全部其它轴的格点资料的读数，只要不使用这一轴的块号。取 $v\ge0$ 光滑紧支，$\lambda\ge1$，定义
$$
      B=\frac12{:}X^2{:}(v),\qquad
      D_\lambda=\frac{\exp(-\lambda B)}{\mathbb E\exp(-\lambda B)},
                      \qquad d\mu_\lambda=D_\lambda\,d\mu .
$$
这里 $\mu$ 是零场极限律。由[同色符号方差](../reconnect/sign.md#两轴的独立符号)，$B$ 可由去号后的磁块表读出，故在 $\mu_\lambda$ 下块号仍相互独立等概。

取固定紧集 $K$ 和固定 $\delta>0$，要求 $v$ 在 $K$ 的某个邻域内有严格正下界。则有
$$
  \boxed{\quad
    \mu_\lambda\{\exists c:\ \operatorname{supp}c\cap K\ne\varnothing,\
                         \operatorname{diam}(\operatorname{supp}c)\ge\delta\}
                                     \le C e^{-a\sqrt\lambda}.
  \quad}                                                            \tag{1}
$$
常数 $C,a>0$ 可依赖所取的几何及 $v$。例如 $K$ 可为分开两套远端的球面，$v$ 只支在包含这球面的有界薄环带。由磁块支撑的连通性，跨过这层而触及两端正距离以外的同一枚磁块满足 (1) 的条件。此处不讨论只在格点上穿过、在磁块极限完全没有正质量的簇。

## 证明

算子 $\sqrt vG\sqrt v$ 为正且核平方可积。以其非负特征值 $b_j$ 对角化，$B$ 的律为
$\tfrac12\sum b_j(\xi_j^2-1)$，其中 $\xi_j$ 是独立标准高斯。故由 $u-\log(1+u)\le u^2/2$ 在 $u\ge0$ 上成立及 Jensen，
$$
          \mathbb E D_\lambda^2\le
                     \exp\!\left(\lambda^2\sum b_j^2\right).
$$
同时 $X$ 在新律下是协方差 $G_\lambda=(\mathcal L+\lambda v)^{-1}$ 的中心高斯场，见[负势的计算 (6)](../arrival/phasecost.md#一份可测的高斯负势)。所以对固定的非负光滑窗
$$
               \mathbb E_{\mu_\lambda}\sum_c c(f)c(g)
                           =G_\lambda(f,g).
                                                                    \tag{2}
$$

固定充分小的 $r<\delta/20$，使 $K$ 的 $20r$ 邻域内 $v\ge v_0>0$。若 $f$ 支在 $K$ 的 $10r$ 邻域，而 $\operatorname{supp}g$ 与 $\operatorname{supp}f$ 的距离至少为 $r$，则
$$
                        G_\lambda(f,g)\le C e^{-a\sqrt\lambda}.
                                                                    \tag{3}
$$
确实从 $\operatorname{supp}f$ 内一点出发，按生成元 $\Delta/(4\pi)$ 的布朗运动表示，在离开起点半径 $r/2$ 球以前不积累 $g$，且杀死率至少为 $\lambda v_0$。出球以后只需 $\|Gg\|_\infty$。若出球时刻为 $\tau$，则
$$
     \mathbb E e^{-\lambda v_0\tau}
          \le e^{-v_0\sqrt\lambda}+\Pr\{\tau\le\lambda^{-1/2}\}
          \le C e^{-a\sqrt\lambda},
$$
最后一步用各坐标的布朗反射界即可。

按[全体磁块的小球下界 (1)](../arrival/extent.md#结论)，在覆盖上述邻域的固定大球上有一份 $A$，满足
$\mu(A>s)\le C e^{-s}$。对有点离 $y$ 至少为 $r$ 的块，在支撑点 $y$ 处有
$$
                        c(B(y,r))\ge b(1+A)^{-3}
$$
其中 $b>0$ 可依赖 $r$ 和几何。这里在 $[r/2,r]$ 取一次固定二进半径，并把对数幂吸入第三次幂。故取固定充分大的 $C_1$，
$$
                   \mu_\lambda(A>C_1\lambda^2)
                              \le C e^{-a_1\lambda^2}
$$
由二阶密度矩和 Cauchy 即得。

在 (1) 的事件中取 $y\in K\cap\operatorname{supp}c$，由[支撑连通](../arrival/extent.md#从一枚质量过小的球向下递推)，可另取 $y'$ 在同一支撑上，$|y'-y|=6r$。在 $K$ 及其 $6r$ 邻域取有限的 $r/10$ 网，以各网点为心放在半径 $3r/2$ 内等于一、支在半径 $2r$ 内的非负光滑固定窗。则有一对这样的窗 $f,g$ 分别盖住 $B(y,r),B(y',r)$，且满足 (3) 的间隔要求。除去上面的例外事件，即有 $c(f)c(g)\ge b'\lambda^{-12}$。用 (2)、(3) 对所有可选的窗对求和即可得到 (1)。

## 翻号所需的一份比较

为明示剩余步骤，给出一个条件式。设 $p_+,p_-$ 是支撑分别在上述球面内外、相距球面均大于 $\delta$ 的实光滑窗，容许带号。另取 $V$ 为只用其它磁轴的固定实线性窗。记 $\nu_\pm$ 为分别按
$$
                     \exp\{t[V+X(p_+)\pm X(p_-)]\}
$$
倾斜的全图律，$\mathcal A$ 为不读 $X$ 块号的资料。假设 $G(p_+,p_-)=0$，例如两份轮廓光滑且有分离的紧支撑。两倾斜的总配分相同。记 $C$ 为有磁块同时触及两份支撑的事件。则
$$
      \nu_+(H\cap C^c)=\nu_-(H\cap C^c)
                              \qquad(H\in\mathcal A).
                                                                    \tag{4}
$$
事实上在 $C^c$ 上给定去号后的表，翻转所有触及第二份支撑的磁块符号，不改变第一窗和 $V$。独立公平符号在这一变换下不变。若涉及无穷多块，磁窗按平方可和的符号级数处理即可。

足以证明
$$
      \lim_{\eta\downarrow0}\limsup_{t\to\infty}
               \nu_+\{\nu_+(C^c\mid\mathcal A)<\eta\}=0
                                                                    \tag{5}
$$
便可推出
$$
          \mathsf D(\nu_+|_{\mathcal A}\mid\nu_-|_{\mathcal A})
                                                        =o(t^2).
$$
确实 (4) 给出资料密度 $d\nu_-|_{\mathcal A}/d\nu_+|_{\mathcal A}$ 至少为 $\nu_+(C^c\mid\mathcal A)$。故 (5) 使反向对数密度的正部除以 $t^2$ 后趋零于 $\nu_+$ 概率。由条件 Jensen，此正部又受 $\mathbb E_{\nu_+}[2t|X(p_-)|\mid\mathcal A]$ 控制。其除以 $t^2$ 后由高斯平移有一致二阶矩，给出所需熵界。

例如取 $\mathcal A$ 为隐藏含 $X$ 的一个真平面后余下的资料。若能证明
$$
 \begin{aligned}
    &\limsup_{t\to\infty}\mathbb E_{\nu_+}[\mathbf1_C D_\lambda]
                                           \le C_2e^{-a_2\sqrt\lambda},\\
    &\lim_{\lambda\to\infty}\limsup_{t\to\infty}
          \nu_+\{\mathbb E_{\nu_+}[D_\lambda\mid\mathcal A]
                                 < e^{-a_2\sqrt\lambda/2}\}=0,
 \end{aligned}                                                       \tag{6}
$$
其中 $G p_++G p_-$ 在 $\operatorname{supp}v$ 的邻域为零，那么 (5) 成立。确实在 $\nu_+$ 下的 $D_\lambda$ 对每个固定 $\lambda$ 仍有原来的二阶矩。取 $H=\{\nu_+(C^c\mid\mathcal A)<\eta\}$，则
$$
       \mathbb E_{\nu_+}[\mathbf1_H D_\lambda]
                    \le \mathbb E_{\nu_+}[\mathbf1_C D_\lambda]
                          +\sqrt{\eta\,\mathbb E D_\lambda^2}.
$$
用 (6) 第二行在 $H$ 上给出下界，先送 $\eta\downarrow0$ 再送 $\lambda\to\infty$ 即可。

第二行有一个仅涉及磁场预测的充分条件。取有界开球或光滑环域 $U$，$\operatorname{supp}v\Subset U$，且两份 $X$ 轮廓在 $U$ 为零。设在 $\nu_+$ 下，$X$ 在 $U$ 的零边界高斯部分独立于 $\mathcal A$ 连同 $U$ 外的 $X$，或者每一份 $t\to\infty$ 的联合子极限都有这一性质。后一情形只要把 $\mathcal A$ 上任一列待测指示量取入共同极限。则 (6) 第二行成立。

为证，写 $X=Y+h$ 于 $U$，其中 $Y$ 有零边界协方差 $G_U$，$h$ 在 $U$ 调和。取光滑紧支于 $U$ 的截断 $\chi$，在 $\operatorname{supp}v$ 邻域为一。给定外部及待测指示量，记 $b_\lambda(h)$ 为 $\exp(-\lambda B)$ 对 $Y$ 的平均，Wick 定心始终用原先无场方差。则
$$
     b_\lambda(0)\exp[-\mathcal E(\chi h)/2]
                     \le b_\lambda(h)\le b_\lambda(0).
$$
下界用高斯平移 $\chi h$，再用 $\exp(-\lambda B(Y))$ 对 $Y$ 的反号不变性和 $\cosh\ge1$。上界由有限维负二次型积分在中心最大，作光滑逼近即可。具体地，$G-G_U$ 在截断区内部有光滑核，定心差为有限常数。零边界场的 Wick 积分用上文的平方可积核对角化，附加固定平移后的一次项有所有实指数矩，故该逼近经 Hölder 可在指数均值下进行。

原来的分母至多 $b_\lambda(0)$，于是对任一这样的指示量 $J$ 都有
$$
             \mathbb E[J D_\lambda]
                       \ge \mathbb E[J\exp(-\mathcal E(\chi h)/2)] .
$$
若只在子极限中使用，固定 $\lambda$ 时可用有限个磁窗逼近 $D_\lambda$，其误差由 $U$ 内不随 $t$ 改变的高斯边缘控制。右边只要 $\mathbb E J\ge\delta_0>0$ 便有与 $\lambda$ 无关的正下界，因为 $\mathcal E(\chi h)$ 几乎必有限且分布固定。
若第二行失败，对任意大的固定 $\lambda$ 可取其坏事件指示量为 $J$ 并取共同子极限，左边至多 $e^{-a_2\sqrt\lambda/2}$，矛盾。

**尚缺两处传递。** (1) 的律是原图按单色负质量倾斜；(6) 首行还含两个磁端及旁轴的倾斜。即使间隙中的 $X$ 磁场边缘没有改变，也还要控制有这些额外倾斜时的实际局部开边。其次，一般带号源不能直接使用[半平面内的条件中心涨落](../arrival/phasecost.md#原先非共线场的二阶响应)来保证所需的零边界高斯部分独立。未据此断言 (5) 或任意绕数的反向传递。
