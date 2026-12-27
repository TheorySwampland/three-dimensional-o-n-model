# 只读余模时，未接场的路径权必须指数增长

**研究推导，待复核。** 在[全轴去均值的报告](../skew/report.md)中取主磁窗，并让精度随极点一起移动。达到严格阈值以后，给出未接场核在典型报告上的指数下界。此时完整报告律趋于纯噪声，后验的主磁向量仍有原来的高斯极限。下面直接给有限图列的条件，涵盖 W 与可积二荷纪录，不要求牛顿核。这里尚未排除这种增长。

## 设定

固定整数 $N\ge3$，有限零场铁磁单位球面，观测点上 $Y_i=w_i s_i$，$w_i>0$。令 $K$ 为一根实轴 $Y^1$ 的二点阵，假定
$$
       Kv=v,\quad v>0,\quad \|v\|_2=1,\quad
              \sup\|K\|_{\rm HS}<\infty .
$$
余处可取 $w_i=0$，只在观测点使用 $K,v$。记
$$
 \begin{gathered}
       F_i=w_i v_i,\quad M=v^{\mathsf T}Y=\sum_iF_i s_i,\quad
               d=1-\langle M_1^4\rangle_0/3,\quad P=I-vv^{\mathsf T},\\
        d\to0,\qquad
        \sqrt{d\log(1/d)}\ll\delta\ll d^{1/3},\qquad
        \lambda=1-\delta,\quad \theta=t\delta,\quad
                 \gamma=\lambda+\theta .
 \end{gathered}
$$
此处 $\ll$ 表两量之比趋零，$t>0$ 固定。例如可取 $\delta=d^{2/5}$。先按 $\exp(\lambda|M|^2/2)$ 乘原律再归一，称为极点先验。在全部颜色报告
$$
                   O=\sqrt\theta\, P Y+\xi
$$
其中 $\xi$ 为独立标准高斯。以 $\Gamma$ 为纯噪声律。给定 $O$ 的后验在原图上加作用
$$
        \sqrt\theta\,O:P Y+\frac\gamma2 |M|^2 .
$$
因 $\|Y\|^2=\sum_i w_i^2$，漏写的常数等于 $-\theta\sum_i w_i^2/2$，下文计算密度时保留它。$\gamma F F^{\mathsf T}$ 是真实的全色铁磁增边，允许保留对角常数。记 $U_k(O)$ 为后验上 $k$ 条指定配对的 $F,F$ 普通桥的总质量，所有这些桥均不得接场，余量上保留整个后验作用，除以当前配分。用实际单位自旋一根实轴的规范，同[未接场的多桥](../skew/riccati.md#有限图上的一次微分)相差的 $\sqrt2$ 已吸入端窗。

## 结论

报告律与 $\Gamma$ 的总变差趋零。对任意固定多项式 $B$，以 $Z$ 表标准 $N$ 维高斯，有
$$
      \mathbb E[B(\sqrt\delta M)\mid O]\longrightarrow\mathbb E B(Z)
                         \quad\text{于真实报告的 }L^1.             \tag{1}
$$
但固定 $t>(N+2)/2$、任意固定整数 $k\ge1$ 时，
$$
   \boxed{\qquad
         \frac d{\delta^2}\log\!\left(\delta^k U_k(O)\right)
             \ge \frac12\left(\frac{2t}{N+2}-1\right)^2
                       -o_{\Pr}(1).
         \qquad}                                                    \tag{2}
$$
即每个严格小于右边主项的数都是概率趋一的下界。可在真实报告或纯噪声下读 (2)。在三维最近邻球面模型，偶周期磁化率端点先取指定热力学极限，在 W 与[可积二荷纪录](strong.md#主磁窗及一条新桥)上取该文的盒内主本征向量及二点阵单位。单轴四阶亏损趋零，平方谱和有界，故以上都适用；对报告及路径在充分大的有限偶周期上操作，近似精度可先按每个 $R$ 选定。有限图列直接在格距上取 $\delta$，区别于[正秩一增边](../arrival/polemode.md)中先固定 $\delta$ 的取限。这里不需要在这个变动的 $\delta$ 上另用张量恢复。

## 原图实场

加 $h M_1$，$h\ge0$。令 $G_h$ 为 $Y^2$ 的二点阵，$m_h=\langle Y^1\rangle_h$，
$a=h^2/2$，$L(a)=\langle e^{h M_1}\rangle_0$。有
$$
 \begin{aligned}
 a-\tfrac12a^2 d&\le\log L(a)\le a,\\
 0\le (m_h)_i&\le h v_i,\qquad
                      \|P m_h\|^2\le h^2 a d,\\
 \|G_h\|_{\rm HS}&\le C(1+a\sqrt d)^2 .                            \tag{3}
 \end{aligned}
$$
首行用[磁根的乘积](../largefield/remainder.md#图与记号)，根参数之和为一，平方和为 $d$。第二行的逐点上界用[加一根同号腿](local.md#在一个偶背景上多添两枚标号)的第一式，或同节的 Stieltjes 比。$v^{\mathsf T}m_h=h(\log L)'(a)\ge h(1-ad)$，故
$\|Pm_h\|^2\le\sum_i(hv_i-(m_h)_i)^2\le h v^{\mathsf T}(hv-m_h)$。

对第三行，[全实轴二点估计 (2)](../blocktilt/axisbound.md#横向磁核)给非负列 $u$ 上
$u^{\mathsf T}G_h u\le C(1+a\sqrt d)^2 u^{\mathsf T}K u$。这一段只用[有限图的比较 (1)](strong.md#一张有限图上的比较)，不要求第四根尺度有上界。具体地，以 $S=u^{\mathsf T}K u$、$V(h)=u^{\mathsf T}G_h u$，该处给
$V'(h)\le C h\sqrt d(S+\sqrt{S V(h)})$，积分 $\sqrt{S+V(h)}$ 即可。$G_h$ 是非负列外积的平均，由横轴符号的条件开边给出，见[两次正分解](strong.md#两次正分解)。以这份表示逐列使用再作 Cauchy，得第三行。

以下用两条简单后果。

* 当 $\theta\|G_h\|_{\rm HS}=o(1)$，实场下的居中全色信号经 $P$ 投影后作精度 $\theta$ 报告，其密度相对 $\Gamma$ 在二次均方下趋一。确实取两个独立居中样本 $X,X'$，平方密度积分等于 $\mathbb E\exp(\theta\langle P X,P X'\rangle)$。由[中心化重叠 (2)–(3)](../largefield/center.md#同一图或两份独立图上的重叠)，$\langle X,X'\rangle$ 和 $(v^{\mathsf T}X)\cdot(v^{\mathsf T}X')$ 的 $p$ 阶范数都至多 $C_N p\|G_h\|_{\rm HS}$，两者相减即可。只读一根横轴同样成立。若 $\sqrt\theta\|Pm_h\|\to0$，不居中的报告也按总变差趋于纯噪声，因只多一个趋零的确定平移。
* 在原图上按闭步共同时间预算开 $m$ 条 $F,F$ 指定配对桥，未归一测度记为 $\Pi_m$，总质量 $\langle M_1^{2m}\rangle_0/(2m-1)!!$。按
$$
      d\mathcal B(a)=\frac1{L(a)}
                          \sum_{m\ge0}\frac{a^m}{m!}\,d\Pi_m
$$
抽取条数、路径与实际时间。写 $q_i$ 为剩余平方半径。则
$$
  \boxed{\qquad
       \mathbb E_{\mathcal B(a)} D\le c_N a,\qquad
       D=\tfrac12\sum_i w_i^2(1-q_i),\qquad c_N=\frac N{N+2}.
       \qquad}                                                     \tag{4}
$$
事实上把全部桥归还给第一轴，第二轴按余量抽样。依[实色卷积](../traceaxis/color.md#一份公共的底层测度)，左边等于
$\sum_i w_i^2\langle(s_i^1)^2-(s_i^2)^2\rangle_h/2$。令 $z_i=s_i^1+\mathrm i s_i^2$。在实场中 $\langle z_i^2\rangle_h/h^2$ 不增，因 $\langle z_i\rangle_h/h$ 与 $\langle z_i^2\rangle_h/(h\langle z_i\rangle_h)$ 都不增。这也可由两荷平衡把正荷场改为 $h^2 F/2$、负荷场改为 $F/2$，再用[同号比值的单调性 (3)](../../../../phase-diagram/work/anisotropy/harmonic.md#改变场强的两个界)；该步对任意非负窗相同。零处的极限为 $\langle z_i^2 \bar z_F^2\rangle_0/8$，由[单点的两根普通腿](../symmetric/loss.md#单点的两根普通腿)至多 $c_N (v_i/w_i)^2$。因 $\sum v_i^2=1$ 得 (4)。

## 两个趋于纯噪声的试验

极点先验的配分比 $Z_\lambda$ 由标准高斯积分等于
$$
   \delta^{-N/2}\int e^{-|u|^2/2}
       L\big(\lambda |u|^2/(2\delta)\big)
              e^{-\lambda |u|^2/(2\delta)}\,\frac{du}{(2\pi)^{N/2}} .
$$
由 (3) 及 $d/\delta^2\to0$，有 $Z_\lambda\sim\delta^{-N/2}$，积分定义的辅助 $u$ 趋于标准高斯，全部固定矩收敛。给定 $u$ 的自旋服从沿 $u$ 方向强度 $h=\sqrt{\lambda/\delta}|u|$ 的实场律。对 $u$ 的任意固定有界集，(3) 和第一条后果给报告一致趋于纯噪声。截尾即得 $(u,O)$ 与独立的标准高斯和纯噪声之积按总变差趋近。反向给定自旋，$u$ 是 $\sqrt{\lambda\delta} M$ 加上独立的方差 $\delta$ 噪声。又 $\sqrt\delta M$ 的小正平方指数矩由 $Z_{\lambda+\delta/2}/Z_\lambda$ 一致控制。故多项式可用截尾，条件期望收缩得 (1)。

再取任意固定 $b>0$ 及
$$
                             a=b\delta/d .
$$
按 $\mathcal B(a)$ 开完所有桥，在 $q$ 上用**原边**重新抽自旋，含实际半径，读同一份去主模全色报告。在开桥资料中可先限制到任何概率有固定正下界的事件 $E$。则报告仍按总变差趋于纯噪声，均匀于这些事件。

证明先看任一单轴，不作事件限制。把已开桥全放到另一根实轴，这一轴的余信号律就是强度 $\sqrt{2a}$ 实场的横向读数。由 (3)，$\theta\|G_h\|_{\rm HS}\le C_t\delta(1+b\delta/\sqrt d)^2\to0$。可取 $\theta'\gg\theta$ 仍使 $\theta'\|G_h\|_{\rm HS}=o(1)$。在精度 $\theta'$，限制 $E$ 后单轴报告密度至多为原单轴报告密度的 $\Pr(E)^{-1}$ 倍，因此相对纯噪声的二阶矩有界。对[各轴精度联合凸的相对熵](../skew/residual.md#给一根轴的支配和联合凸性)应用
$$
      \mathcal H_E(\theta,\ldots,\theta)
         \le \frac{\theta}{\theta'}\sum_{j=1}^N
                                      \mathcal H_E(\theta'e_j) .
$$
这只须 $N\theta\le\theta'$，各项熵由二阶矩上界控制。故全轴报告总变差趋零。

## 保留所有新增边切口

给定报告，写 $Z(O)$ 为极点先验在观测后与原图相比的未归一配分，含常数 $-\theta\sum_i w_i^2/2$，故 $Z(O)/Z_\lambda$ 为相对 $\Gamma$ 的密度。余图上按原边作报告，记相应密度为 $L^q_\theta(O)$。则
$$
 \boxed{\quad
    Z(O)U_k(O)\ge
       \sum_{m\ge k}\binom{m-1}{k-1}\gamma^{m-k}
                         \int e^{-\theta D} L^q_\theta(O)\,d\Pi_m .
       \quad}                                                       \tag{5}
$$
事实上按[标记路只保留自己的新增边](../skew/report.md#标记路只保留自己的新增边)，把 $k$ 条未接场路径上的全部新增边切开，得到 $m$ 条原图有序段。各段端点权是同一 $F$，每次切开另给 $\gamma$，分割成 $k$ 组有 $\binom{m-1}{k-1}$ 种。此处在普通作用里保留自边，所有端点均可相同，见[含自边的切口](../skew/riccati.md#有限图上的一次微分)。用余量 $q$ 保留全部实场和 $\gamma|M|^2/2$ 后，在余图配分里丢掉 $\lambda |M|^2/2$ 只会使积分变小。其余作用连同常数恰是 $e^{-\theta D}L^q_\theta(O)$，因为余图的报告常数只扣 $\theta\sum_i w_i^2 q_i/2$。使用的是给定报告后真实余图配分的正性。

任取 $c_N<c'<1-1/t$，限制到 $E=\{m\ge k,D\le c'a\}$。由 (4) 及 (3) 的 $L(a)$ 下界，$\mathcal B(a)$ 下 $E$ 的概率有严格正下界。对 $m\ge k$ 使用
$$
                  \gamma^{m-k}\ge\gamma^{-k} e^{-a/\gamma} a^m/m!
$$
并把组合数换成一，得 (5) 右侧至少
$$
        \gamma^{-k} e^{-a/\gamma-\theta c'a}
             L(a)\Pr_{\mathcal B(a)}(E)\, L_E(O).
$$
$L_E$ 为上一节第二个试验的报告密度，故 $L_E\to1$ 依 $\Gamma$ 概率成立。又 $Z(O)/Z_\lambda\to1$ 同样成立，$\log Z_\lambda=O(\log(1/\delta))=o(\delta^2/d)$。用 (3) 得
$$
       \frac d{\delta^2}\log(\delta^k U_k(O))
          \ge b\,[t(1-c')-1]-b^2/2-o_{\Pr}(1).
$$
取 $b=t(1-c')-1$，再让 $c'\downarrow c_N$ 即为 (2)。

[完全图上的反例](../skew/complete.md)提醒未接场核不是磁二阶矩。那一例的初始主磁单位下，$\|K\|_{\rm HS}$ 无界，本页还不能从 (1) 和有界平方谱直接得到与 (2) 相反的上界。
