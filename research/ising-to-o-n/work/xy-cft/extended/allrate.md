# 所有物理荷在完整相位表上的熵率都等于底能

**伸缩不动磁聚点上的研究推导，待复核。** 接[每个候选的相位率 (1)–(2)](phasepressure.md#全表的相位率)。记 $\beta$ 为物理荷，在平稳律 $\nu_\beta^A$ 下读取两侧相位 $t,t-\beta$ 和共同环 $c$。按真空后验负对数定义 $b_\beta(h)$，故 $\mu_c(t+h)$ 的典型率为 $b_\beta(h)$。记
$$
               e_\beta(h)=h_C(\beta)+b_\beta(h)
$$
为将本侧相位加 $h$ 后相对于真空整表的对数似然率。$e_\beta(0)=e_\beta(-\beta)=h_A(\beta)$。物理长度单位仍为 $an=n|\log\rho|$。

## 结论

对每一枚 $\beta$ 有
$$
          \boxed{\qquad h_A(\beta)=d_\beta .\qquad}                 \tag{1}
$$
这里没有要求 $\beta$ 不能写成两枚更低荷之和。对任意 $h\ne k$，
$$
          \boxed{\qquad
             \tfrac12[e_\beta(h)+e_\beta(k)]\ \ge\ d_{h-k},
                \qquad}                                           \tag{2}
$$
等号恰在 $\{h,k\}=\{0,-\beta\}$ 成立。特别
$$
          \boxed{\qquad
             2d_\chi<b_0(\chi)=b_0(-\chi)<\infty
                            \qquad(\chi\ne0).
                \qquad}                                           \tag{3}
$$
因此真空典型样本上的改号代价严格大于相应 Hellinger 亲和的两倍对数率。

若 $h_C(\beta)<d_\beta$，则必有至少一枚 $h\notin\{0,-\beta\}$ 满足
$$
           2\max(d_h,d_{h+\beta})<d_\beta+h_C(\beta).
                                                                    \tag{4}
$$
还可取 $e_\beta(h)=e_\beta(-\beta-h)=h_C(\beta)$。若这两枚标号相异，则有 $d_{2h+\beta}<h_C(\beta)$。本页没有给出一般情形 $h_C=h_A$。

## 两候选的根积作证

取 $\eta=h-k$。在平稳率的典型样本上，两候选 $t+h,t+k$ 在真空下的根积为
$$
           \exp\{-an[(b_\beta(h)+b_\beta(k))/2+o(1)]\}.
$$
同样可以要求在第一候选读出的任一固定有界实单元量 $B$ 的经验平均逼近其在平移后 $\nu_\beta^A$ 下的均值。取单元时可合并固定多档，并留正端点余量。按[两候选同时作证](phasepressure.md#两个候选同时作证)的投影论证，在给定的 $c$ 上只要求存在这样一个标号。所余共同环事件在 $\nu_\beta^C$ 下概率趋一，真空概率至少为
$\exp[-an(h_C(\beta)+o(1))]$，由[完整环似然率 (1)](../clock/rate.md#观察和结论)即可。因此根积测度 $H_{\eta,n}$ 在这一经验平均附近的质量至少为
$$
            \exp\{-an[(e_\beta(h)+e_\beta(k))/2+o(1)]\}.
$$
用[根积的总率 (2)](rootrate.md#压强)得 (2)。如果平移后的 $\nu_\beta^A$ 与 $\nu_\eta^A$ 不同，由该处 (3) 取有严格增益的经验平均，得到严格不等式。区分两律完全沿用[普通环、同能层及实施者的区分](phasepressure.md#两个候选同时作证)，只剩 $\{h,k\}=\{0,-\beta\}$。若区分读数本来用了完整单元，放入略大的固定单元即可保留端点余量。

取非平凡 $\beta$ 的 $h=0,k=-\beta$，即得 $h_A(\beta)\ge d_\beta$。相反方向由[两侧的真空 Cauchy](../clock/rate.md#似然的近超可加性)已知。平凡荷直接为零。故有 (1) 及 (2) 的全部等号情形。在真空取 $h=\chi,k=0$ 给 (3)，有限性已由[负矩](phasefloor.md#结论)保证。

最后按 $\min_h b_\beta(h)=0$ 取 $e_\beta(h)=h_C(\beta)$。在 (4) 的假设下它与两侧都不同，分别用 (2) 即得 (4)。相位对称给 $e_\beta(-\beta-h)=e_\beta(h)$，再用一次 (2) 得余述。
