# 同一终时的四阶检验只读留下的弱响应点

**研究推导，待复核。** 在[剩余剂量](reserve.md)的筛选中，把三阶的平方也纳入保留费用。筛去二点或三阶响应过大的点以后，真实终时桥仍保留绝大多数入层位置。剩余集合在同一份报告上必须有四阶响应。本页的四阶下界是对该集合求和，另有保留局部误差的逐行式。

## 试验

采用[首达位置试验](reserve.md#结论)的模型、选态、W、宽纪录和多质量假设。仍写 $A=td\to\infty$，$\mu_s$ 为给出报告后的留盒未接场桥，$B_i$ 只读首达位置的占时。对保留点 $i\in D$ 置 $v_i=t-w_i\in[t/2,t]$，对已删点 $v_i=0$。$V$ 为它们按全色重复的对角阵。用[线性反馈 (1)](feedback.md#任意可预测速率)，记
$$
   g=\operatorname{Cov}_s(q,U+b^\top q),\qquad
   H=\kappa_s(U+b^\top q,q,q),\qquad
   J=\kappa_s(U+b^\top q,q,q,q),\qquad C=\operatorname{Cov}_s(q,q).
$$
置
$$
 \begin{aligned}
      D_i&=\sum_j v_j\|H_{ij}\|^2,\qquad
      L_i=\tfrac12\sum_{j,k}v_jv_k\|J_{ijk}\|^2,\\
      R_i&=\operatorname{tr}_i\big(C V H V H\big).
 \end{aligned}
$$
$\operatorname{tr}_i$ 表示只对位置 $i$ 的对角颜色块取迹。$D$ 表保留的位置集，$D_i$ 为非负标量。

可取任意 $1\le h\le A$，令 $\theta=\delta h/A$。在[逐点删读方案](reserve.md#每个位置何时读何时删)中作两处替换。

* 高响应的删除条件用 $|g_i|^2+D_i\ge\theta B_i$。同时删除时都用这一批删去前的 $V$。
* 每次选择再读的点时，找满足 $L_i-2R_i<\delta B_i$ 的保留点，按编号取第一个，找不到就结束。这里用更新后的 $V$。

沿用该文的单段时长及其余删除、实场、预算规则。取任意 $0<\epsilon\le1$。在充分大 $R$ 和充分细网格上，仍有统一正概率事件，同时满足[原结论 (1)–(2)](reserve.md#结论)中的终时质量、实场、反馈窗和路径边缘估计，且
$$
 \boxed{\begin{aligned}
       \int\sum_{k=-d}^d \mathbf1_{\{I_k^\gamma\notin D\}}\,d\nu
                            &\le C d(\epsilon+h^{-1}),\\
       B_i\ge\epsilon/R^2,\qquad |g_i|^2+D_i
                            &\le \theta B_i\qquad(i\in D),\\
                           L_i&\ge\delta B_i+2R_i\qquad(i\in D).
 \end{aligned}}                                                      \tag{1}
$$
这里 $\nu$ 是同一份终时报告下的真实留盒未接场桥概率，所有量都在同一终时计算。特别对 $h$ 充分大及 $\epsilon$ 充分小，
$$
  \boxed{\quad
    \sum_{i\in D}|g_i|^2+t\sum_{i,j\in D}\|H_{ij}\|^2
                       \le C\theta d,\qquad
     t^2\sum_{i,j,k\in D}\|J_{ijk}\|^2\ge c\delta d .
         \quad}                                                     \tag{2}
$$
可让 $h\to\infty$ 而 $h/A\to0$。

## 为何总费用可行

将保留的预测费用改成
$$
             P=g^\top Vg+\tfrac12\operatorname{tr}(V H V H).
$$
删除一批时，$P$ 的下降量至少为
$$
       \tfrac12\sum_{i\text{ 本次删去}}v_i\big(|g_i|^2+D_i\big).
$$
确实只取二次和中第一枚位置被删的项已经足够。固定 $V$ 时对 $H$ 作 Itô 计算。只读 $i$ 时，用 $\Lambda$ 表该点的全色投影，$dH$ 的漂移率为 $-(C\Lambda H+H\Lambda C)$，故 $\tfrac12\operatorname{tr}(VHVH)$ 由 $H$ 得到的漂移率为 $L_i-2R_i$。由 $V'=-\Lambda$ 另有 $-D_i$，恰好抵消 $dg$ 给出的二次项。

于是沿用[删点总预算](reserve.md#支付高二点处的删点)，初值不变是因为 $H_0=0$。$P$ 每次下降中的删点费用合计记为 $Z$，则 $\mathbb E Z\le C\delta+o(1)$。由高响应删去的位置，在各自删去时的 $B_i$ 合计至多 $4Z/(t\theta)$，期望至多 $C d/h$。其余的删点和终时条件如[原证明](reserve.md#有多少真点被删)，即得 (1)。

单个 $R_i$ 未必非负，但有
$$
           \sum_i v_i R_i
                    =\|C^{1/2} V H V^{1/2}\|_{\rm HS}^2\ge0.
$$
因此 (1) 最后一行乘 $v_i$ 以后求和就得 (2)，这里在保留点有 $t/2\le v_i\le t$，且由首达占时与首达概率的比较有 $\sum_{i\in D}B_i\asymp d$。

## 哪些位置能缺少四阶

在同一份报告上取任意
$$
          E\subset\{i\in D:L_i\le \delta B_i/2\}.
$$
记 $C_E$ 为真实后验协方差在 $E$ 全部坐标上的主子阵，记
$$
                  P_4=\frac{t^2}{\delta d}
                              \sum_{i,j,k\in D}\|J_{ijk}\|^2.
$$
则
$$
  \boxed{\qquad
    \nu\otimes\operatorname{Unif}\{I_k^\gamma\in E\}
           \le C\, P_4\,\frac{h}{d}\,\|C_E\|_{\rm op}.
     \qquad}                                                       \tag{3}
$$
故在 $P_4$ 有界时，若四阶行过小的位置仍承载固定比例的首达概率，则这些位置本身的后验协方差算子范数至少为 $c d/h$。这里可在看到整份报告后才选 $E$。

确实令 $P_E$ 为坐标投影，
$$
    Z_0=C^{1/2} V H V^{1/2},\qquad Z_E=C^{1/2}P_E V H V^{1/2}.
$$
由 (1)，
$$
 \begin{aligned}
     \|Z_0\|^2&\le \tfrac12\sum_i v_i L_i\le C\delta td P_4,\\
     \|Z_E\|^2&\le\|C_E\|_{\rm op}\sum_{i\in E}v_i^2D_i
            \le\|C_E\|_{\rm op}\,t^2\theta\sum_{i\in E} B_i,\\
     -\langle Z_E,Z_0\rangle
        &=-\sum_{i\in E}v_i R_i\ge c\delta t \sum_{i\in E} B_i.
 \end{aligned}
$$
对末式作 Cauchy，代入 $\theta=\delta h/(td)$，再用[首达比较 (5)](reserve.md#支付高二点处的删点)即得 (3)。仍需控制 (2) 的割内四阶总量，或同时排除 (3) 所允许的大协方差分支。
