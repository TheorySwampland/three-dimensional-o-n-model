# 所有路径共有的两份正量

**研究推导，待复核。** 在三维自由零场 XY 的 [W](../normalization.md) 下，采用[分段楔内移](path.md)的 $H_0=P_u,\ Q_0=P_{y^2},\ D=D_-$、$p=P_v,\ k=P_y,\ G_t,\ A_b,\ W_b(t)$，本页不要求交循环。写
$$
               \mathcal V=\operatorname{Dom}\sqrt{H_0}
                                     \cap\operatorname{Dom}\sqrt{Q_0}.
$$
$H_0,Q_0$ 分别为整个物理空间的光向能量及外楔交的二次矩。$D$ 由所有同总长度路径的楔像的**并**产生，$0\le D\le H_0$ 且与 $H_0$ 强交换。

## 两个方向各给一份正量

有非负自伴 $K$，不依赖 $b>0$，满足
$$
 \boxed{\begin{aligned}
       K&=b^2 A_b D A_b^*,\qquad
                         0\le K\le Q_0,\qquad [K,Q_0]=0,\\
       e^{-iuQ_0}D e^{iuQ_0}
         &=u^2 e^{iH_0/u} K e^{-iH_0/u}\qquad(u>0).
 \end{aligned}}                                                      \tag{1}
$$
此处方括号表示强交换。$K$ 的正时间酉群保持每份[外截锥代数](../atlas/detector.md#结论) $\mathcal N_b=A_b\mathcal M A_b^*$ 的正向包含。尚未证明 $D$ 非零。

确实 $G_t$ 保持 $\mathcal M$，把 $H_0$ 乘 $e^{2t}$，$Q_0$ 乘 $e^{-2t}$，把总长度 $a$ 的所有路径变为总长度 $a e^{2t}$ 的所有路径。由[模群的取值](path.md#两个半侧模包含)得
$G_tD G_{-t}=e^{2t}D$。$D$ 与每个 $W_b(t)$ 强交换，故
$$
            A_{be^t}^* A_b D A_b^* A_{be^t}=e^{2t}D .
$$
这给出首式 $K$ 与 $b$ 无关，也给出第二行的正半轴。用[精确二次项](../action/speed.md#抛物线)，对 $v\in\mathcal V$，
$$
      K[v]\le b^2 H_0[e^{iQ_0/b}e^{ibH_0}v]
               \le\big(b\sqrt{H_0[v]}+\sqrt{Q_0[e^{ibH_0}v]}\big)^2 .
$$
由[根号位置的 Lipschitz 界](../weakform/curvature.md#把下界用在整条平移轨道上)，右侧趋于 $Q_0[v]$。$\mathcal V$ 在 $Q_0$ 形式图稠密，先在 $p$ 的有界带作半径截断，再用[余弦平滑的传播](window.md#保持传播范围的平滑)取得共同图核心。故 $K\le Q_0$。

由 (1) 的正半轴，$u^{-2}e^{-iuQ_0}D e^{iuQ_0}$ 在 $u\to+\infty$ 时强预解趋于 $K$。把 $u$ 换成 $u+c$，任一固定实 $c$ 都给相同极限，因此 $K$ 与 $Q_0$ 强交换。对每个 $b>0$，$K$ 保持 $\mathcal N_b$ 的正向包含，因 $D$ 保持 $\mathcal M$ 的正向包含。

再说明负半轴。楔模共轭 $J$ 保持 $H_0,Q_0,D$，后者由正向包含的 Borchers 关系给出。$J$ 将 $A_b$ 搬为 $A_{-b}$，故 (1) 在负半轴先以 $J K J$ 代 $K$ 成立。下一节使用实结构时可分别读取两个符号，不能单单从 $[K,Q_0]=0$ 得 $JKJ=K$。

## 反向式

记 $K_+=K,\ K_-=J K J$。由上一节
$$
         e^{-iuQ_0}D e^{iuQ_0}
               =u^2 e^{iH_0/u}K_{\operatorname{sgn}u}e^{-iH_0/u}.
                                                                    \tag{2}
$$
两份正量都与 $Q_0$ 强交换，且都由 $Q_0$ 上盖。下面保留这两份的区别。
