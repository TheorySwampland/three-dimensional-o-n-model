# 自适应观测全部磁坐标后的主模条件累积量

**研究推导，待复核。** 在[任意精度余报告](precision.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录和共同子列上工作。这里给出允许读取主模式本身的版本。令 $V z=v\otimes z$，$Y$ 是含所有实色的完整格点向量，$M=V^{\mathsf T}Y$，$X=(I-VV^{\mathsf T})Y$。

## 实验与结论

一份有限步线性高斯报告 $\mathcal D$ 每步读 $J_i Y+\xi_i$，$\xi_i$ 独立标准高斯，$J_i$ 可由此前报告及独立随机种子确定。对实现的读数 $w_i$ 记
$$
             \Lambda=\sum_i J_i^{\mathsf T}J_i\preceq T I,\qquad
             b=\sum_i J_i^{\mathsf T} w_i .
$$
$T>0$ 任意固定。相对纯噪声，在给定信号 $Y=y$ 时的似然为
$L_{\mathcal D}(y)=e^{b^{\mathsf T}y-y^{\mathsf T}\Lambda y/2}$。置
$$
         H=V^{\mathsf T}((I+\Lambda)Y-b),\qquad
             Q=I+V^{\mathsf T}\Lambda V .
$$
给 $z\in\mathbb R^N$，定义
$$
      h_k(\mathcal D)=\left.\partial_z^k\right|_0
        \mathbb E\!\left[e^{z^{\mathsf T}H-z^{\mathsf T}Qz/2}
                                           \mid\mathcal D\right],
      \qquad h_k^0=\mathbb E\mathcal H_k(M).
$$
导数取有序指标张量，$\mathcal H_k$ 为标准高斯的 Hermite 张量。对每个固定 $k\ge1,\ 1\le p<\infty$，有 $a>0$ 一致满足
$$
              \boxed{\quad
               \|h_k(\mathcal D)-h_k^0\|_{L^p(\mathrm{HS})}
                                            \le C\eta^{k+a}.
                \quad}                                              \tag{1}
$$

在 (1) 中把两边的系数都换成对数导数也成立。确实 $\eta^{-j}h_j^0$ 是 $l_R$ 的原点导数，有固定上界，故按加权次数用 (1) 的较高次均值及 Hölder 即可。特别对完整报告 $W=\sqrt T Y+\xi$，真实后验为格点模型加实场 $\sqrt T W$，因为 $Y$ 的平方模确定。此时有
$$
 \boxed{\begin{aligned}
   \mathbb E[M\mid W]&=\frac{\sqrt T}{1+T}V^{\mathsf T}W
                                                    +O_{L^p}(\eta^{1+a}),\\
   \operatorname{Cov}(M\mid W)&=\frac1{1+T}I+O_{L^p}(\eta^{2+a}),\\
   \operatorname{cum}_k(M\mid W)
      &=(1+T)^{-k}\operatorname{cum}_k M
                              +O_{L^p}(\eta^{k+a}) \qquad(k\ge3).
 \end{aligned}}                                                     \tag{2}
$$
在任一实单位色方向，第四累积量主项为 $-3\eta^4/(1+T)^4$。

## 为什么要平移观测信号

对任何实现的报告有恒等式
$$
       e^{z^{\mathsf T} M-|z|^2/2}
            \frac{L_{\mathcal D}(Y-Vz)}{L_{\mathcal D}(Y)}
                       =e^{z^{\mathsf T} H-z^{\mathsf T}Qz/2}.
                                                                    \tag{3}
$$
于是 (1) 比较的是原信号倾斜为 $e^{z\cdot M-|z|^2/2}d\mathbb P$ 后，报告改读 $Y-Vz$ 的密度在原点的各阶导数。

只需对完整 $T I$ 报告证明 (1)。事实上任何上述方案均可从完整报告以同一个随机核产生，对每个确定输入向量都适用。可在最后补上精度 $TI-\Lambda$ 的独立新报告，合计统计量 $b_{\rm all}$ 条件于输入 $y$ 时为 $\mathcal N(T y,T I)$。噪声部分的矩母函数将每一步按当前精度扣去高斯平方后作鞅，最终总精度确定即可计算。且整份历史的似然只经 $b_{\rm all}$，故给定 $b_{\rm all}$ 后的条件核不依赖输入，见[补足精度](../fock/renyi.md#由各组条件密度合成)。
将此核用于 $Y-Vz$，再用 (3)，表明原方案的 $h_k(\mathcal D)$ 是完整报告读数 $h_k(W)$ 的条件平均。固定图上导数与传核可交换，因为 $Y$ 有界、完整报告的平移高斯密度在实紧集可逐次按一次范数求导。故用条件 Jensen 即可。该论证也适用于有同样似然与补足精度性质的连续报告。

## 低报告中保留主模

现在证明完整报告的 (1)。在[给定低模的短展开](short.md#切分和结论)中，将 $A$ 改为包括全部主读数，
$$
       A=(M,A_1),\quad A_1=FP Y,\qquad U=(I-F)Y .
$$
$\Sigma=I+T\operatorname{Cov}A$，$x=(x_0,x_1)$ 为低模报告，$x_0$ 对应主读数。对 $|u|\le1$ 的实列，仍置 $h=u/\eta,\ d\nu_h=e^{h\cdot M-|h|^2/2}d\mathbb P$，$l_R(u)=\nu_h(1)$。取
$$
  \begin{aligned}
       A(h)&=(M-h,A_1),&
       g_x(h)&=\frac{\varphi_I(x-\sqrt T A(h))}{\varphi_\Sigma(x)},\\
       T_j(u,x)&=\frac1{\sqrt{j!}}
                         \int g_x(h)\, U^{\otimes j}\,d\nu_h .
  \end{aligned}
$$
定义
$$
     \rho_x=\eta^{-k}\left[
          \left.\partial_z^k\right|_0
             e^{z^{\mathsf T}((1+T)M-\sqrt T x_0)-(1+T)|z|^2/2}
                                                   - h_k^0\right]
$$
的某一固定张量分量。按 (3)，$g_x(0)$ 乘 $\rho_x$ 的高模张量恰满足
$$
      J_{j,x}^{\rho_x}
           = \partial_u^k T_j(0,x)-(\partial_u^k l_R)(0)\,T_j(0,x).
                                                                    \tag{4}
$$
这里 $J_{j,x}^\omega=\mathbb E[g_x(0)\omega U^{\otimes j}]/\sqrt{j!}$。下面证明[短展开 (1)](short.md#切分和结论)对 $\omega=1,\rho_x$ 仍按原式成立。

### 对数幂界

沿用短展开的 $b_\eta=\log(1/\eta)$、$|x|\le B\sqrt{b_\eta}$、$j\le J_* b_\eta$。高模 $U$ 未变。[低模换元](short.md#低模的高斯换元)仍成立，所用的
$$
       \log\mathbb E_{\mu_h} e^{s\cdot A(h)}
                         =s^{\mathsf T}(\operatorname{Cov}A)s/2+o(1)
              \qquad(|s|\lesssim\sqrt{b_\eta})
$$
由原文的累积量估计得到。主模的一次项被 $M-h$ 精确消去线性预报，余下的误差同原文。因此 $J_{0,x}^1\ge c$，$T_j$ 在实球上仍有任意给定 $L$ 的上界 $C e^{\epsilon|x|^2-2Lj}$，只须选小胞径。

在[多项式逼近](short.md#保留低模报告后的极点微分)中，用
$e^{-\mathrm i \sqrt T \xi\cdot A(h)}$ 替换纯余坐标的相位。该页的 $L^4$ 误差估计不变，因为 $M-h$ 也有[各阶矩 (4)](tilt.md#有限个观测量与低空间模式)。在原点取至多 $k$ 次 $u$ 导数时，每次对相位微分多付至多 $C|\xi|/\eta$，Taylor 余项次数从 $m$ 降至至少 $m-k$。故仍可将逼近的导数误差取为 $\eta$ 的任意指定幂。复球 $|u|\le2$ 上，除了 $Y$ 的张量收缩，平移项至多多出 $(1+2/\eta)^m$ 和二项式系数。所用的[复大圆估计 (3)](degree.md#次数不超过对数常数倍时的复大圆)在证明中先对 $Y$ 做再投影，故仍适用。$m=O(b_\eta)$，总上界仍为 $e^{C b_\eta^2}$。同样作多项式截断和 Markov 不等式，得
$$
            \|J_{j,x}^{\rho_x}\|_{\rm F}
                               \lesssim b_\eta^{4k} e^{\epsilon |x|^2-2L j}.
                                                                    \tag{5}
$$

### 先对主模的傅里叶变量完成平方

写 $\xi=(\xi_0,\xi_1)$ 与 $(M,A_1)$ 对应。将 $T_j$ 中 $g_x(h)$ 换为上面相位，记所得为 $B_j(u,\xi)$。在
$|\xi|\le C_1\sqrt{b_\eta}$，上一段的导数论证给
$$
       \|(\partial_u^k B_j)(0,\xi)
                     -(\partial_u^k l_R)(0) B_j(0,\xi)\|_{\rm F}
                                   \lesssim b_\eta^{4k}e^{-2Lj}.
$$
余下的 $\xi$ 可用
$\eta^{-k}(1+|\xi|)^k C_k^{j+1}$ 的上界，取 $C_1$ 足够大。

还需对小频率得到带幂次的界。令
$u'=u-\mathrm i\eta\sqrt T\,\xi_0$，则
$$
        B_j(u,\xi)=\frac{e^{-T|\xi_0|^2/2}}{\sqrt{j!}}
               \int e^{-\mathrm i\sqrt T \xi_1\cdot A_1}
                                         U^{\otimes j}\,d\nu_{u'/\eta}.
$$
$A_1,U$ 又都是 $X$ 的正交投影。对原始 $l$ 次余张量 $A_l(u')$（这里沿用[逐次张量](degree.md)的字母，只在本式表示张量），有
$$
        \|(\partial^k A_l)(u')-(\partial^k l_R)(0) A_l(u')\|_{\rm F}
                       \le C\eta^a
                  \qquad(u=0,\ |\xi|\le C_1\sqrt{b_\eta},\ l\ge0).
$$
确实[极点参数的小复邻域 (2)](degree.md#极点参数的小复邻域)处理换成高斯时的误差，主项中的
$(\partial^k l_R)(u')-(\partial^k l_R)(0)l_R(u')$ 至多 $O(|u'|)$，由复紧集上的根乘积上界和 $l_R(0)=1$。
展开 $A_1$ 的相位，按[小报告估计 (8)](short.md#小报告上的幂次改进)逐项求和，得
$$
       \|(\partial_u^k B_j)(0,\xi)
                     -(\partial_u^k l_R)(0) B_j(0,\xi)\|_{\rm F}
                     \le C\eta^a 2^{j/2} e^{C_T|\xi|^2}.
$$
于是只在 $|\xi|\le c_3\sqrt{b_\eta},\ j\le c_2 b_\eta$ 用此式，较大的 $\xi$ 用前面的对数幂界与高斯尾，较大的 $j$ 用 (5)。选取顺序同[短展开结尾](short.md#小报告上的幂次改进)，即有小 $x$ 上额外的正幂。

## 回到后验

此时可应用[高模式截断和后验换元](precision.md#在高模式上截断次数)。这里只须检查 $\rho_x$ 随 $x$ 变化的两处。

* 固定低报告值 $x$ 时，$\|\rho_x\|_{2q}\lesssim\eta^{-k}(1+|x|)^k$ 在零场下成立，因 $M$ 各固定矩一致有界。故在 $|x|\le B\sqrt{b_\eta}$ 内，所引页 (4) 的粗界只需增大一个固定指数。所有复时间平滑只动高部的报告，$x$ 在那些步骤保持不变。
* 回到真实报告 $W$ 时，$(1+T)M-\sqrt T x_0=M-\sqrt T V^{\mathsf T}\xi$，其固定高矩一致有界。因此 $\|\mathbb E[\rho_{x(W)}\mid W]\|_{2p}\lesssim\eta^{-k}$，可同时用于该页 (8) 后的高次余项插值及丢掉大 $x$。低报告的高斯尾仍由实场上界给出。

其余条件负矩和次数求和均保持不变。故 $\|\mathbb E[\rho_{x(W)}\mid W]\|_p\lesssim\eta^a$，即 (1) 的完整报告情形。

这项结果的 $T$ 是在主模单位下固定的精度上限。它没有将微观强度固定的格点场，也没有将 $o(R)$ 薄带内足以复原真面预测的全部读数，纳入同一精度上限。
