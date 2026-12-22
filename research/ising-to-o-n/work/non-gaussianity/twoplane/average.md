# 远端在任意大壳平均的一访

**研究推导，待复核。** 取[辅助偶极](envelope.md)的三维临界球面模型，任意固定有限 $N\ge2$。写 $|x|=|x|_\infty$，$H_{uv}(x)=C(2x-u-v)$，$a_D=X_D/D^3$。固定 $3/2<\rho<3$，$B(s)=\max_{l\le s}(l/s)^\rho b_l$。以下不假设磁场 Wick 性。将[近腿自洽估计](../../embedding/association/residence-power.md)改成全程在远端求和，以避开对一般球面模型的单腿镜移或增边单调性要求。

## 结论

若 $s=|u|\vee1\le D$，置 $g_D^*=g(\lfloor D/4\rfloor)$，则对 $s\le D/32$，
$$
 \boxed{\qquad
     \frac{1}{D^3}\sum_{D/2+s\le |v|\le 3D-s} H_{uv}(0)
                                 \lesssim g_D^* B(s).
 \qquad}                                                           \tag{1}
$$
特别是对 $s\le D$，远端壳用 $[D/C,CD]$，右端用 $a_D B(s)$ 亦可，常数依赖固定 $C$。当 $D\asymp s$，可用逐点界。另对普通窗 $M_R=\sum_{Q_R}z_x/\sqrt{\langle|\sum_{Q_R}z_x|^2\rangle}$，
$$
     \langle \bar M_R^2 z_x^2\rangle\lesssim B(R)\quad(x\in Q_R),
       \qquad \sum_{j\le n}\sum_{x\in Q_{2^j}}
                    \langle\bar M_{2^j}^2 z_x^2\rangle^2
                     \lesssim\sum_{Q_{2^n}}K .
                                                                    \tag{2}
$$

## 从近端换到一座可平均的盒

对 $s$ 充分大用[首个倍增距离 (2)–(5)](envelope.md#分离多点)，以 $s$ 作输入，选 $r\le s/256$，有
$$
     A=g(r),\quad g(r/16)\lesssim A,\qquad
                 B(r)\sqrt{g(s)/A}\lesssim B(s).
$$
取小盒 $E$ 在 $r e_1$ 的 $\epsilon r$ 邻域内，限制第一坐标至少为 $r$，使 $|E|\gtrsim r^3$。则 $G(y)\gtrsim A$ 对 $y\in E$ 成立。确实由轴向倍增和[轴点邻域反射差](../../large-charge/endpointspread.md)，在 $r e_1$ 附近沿 $e_1,e_1+e_2,e_1+e_3$ 逐步移动，用中间正转移的 $O(1/r)$ 单步差，累计误差至多 $C\epsilon A$。若应用该证明时需更大固定倍率的轴向倍增，如 $g(r/256)\lesssim A$，在选距时将公比由 $16$ 改为 $256$，并把 $C_*$ 取大于 $256^{2\rho}$。有界小 $r$ 可只取轴点。

用[轴点链 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)得 $H_{uy}(0)\lesssim B(r)\sqrt{g(s) A}$。在[三角式 (1)](../../large-charge/labelexchange.md#三角不等式)中用 $y$ 作中间点，故
$$
 \begin{aligned}
   H_{uv}(0)&\le
         2\frac{G(v)}{G(y)}H_{uy}(0)+
         2\frac{G(u)}{G(y)}H_{yv}(0)\\
       &\lesssim G(v)B(s)+\frac{g(s)}{A} H_{yv}(0).
 \end{aligned}                                                     \tag{3}
$$
若 $s\le |v|\le64s$，对末项也用轴点链，有 $H_{uv}(0)\lesssim g(s) B(s)$。交换两个普通端可处理 $|v|\asymp s$ 的其它固定比例。$s$ 有界时对全式直接用[四标签界](../../large-charge/labelexchange.md#三角不等式)的 $H_{uv}(0)\lesssim G(u)G(v)$。

以下设 $D\ge32s$，用随 $s$ 改变的远端壳 $\mathcal A_{D,s}=\{D/2+s\le|v|\le3D-s\}$。在 $E$ 及此壳平均 (3)，用 $G(v)\le g_D^*$，作平移 $H_{yv}(0)=H_{0,v-y}(-y)$。只需上控
$$
   \mathcal M(r,D)=\frac1{r^3 D^3g_D^*}
       \sum_{\substack{r/2\le |p|\le2r\\t\in\mathcal A_{D,s-2r}}}
                      H_{0t}(p) .
$$
对固定的整数 $s$，令 $Z_s$ 为一与 (1) 左右两侧比值在 $1\le |u|\vee1\le s,\ D\ge32(|u|\vee1)$ 的上确界之较大者。$Z_s$ 有限，由 $H_{uv}(0)\lesssim G(u)G(v)$ 即知。取奇数 $m\ge3$ 使 $m(3-\rho)>3$，将证
$$
                 \mathcal M(r,D)\lesssim B(r) Z_s^{1/m}.
                                                                    \tag{4}
$$

## 一枚远端只在一个末项出现

记 $\mathcal D=\{p:r/2\le|p|\le2r\}$。在 $\mathcal D$ 内取直径至多 $r/16$ 且互距至少 $l$ 的 $m$ 个点 $x_i$，$1\le l\le r/16$。对任一号表 $\varepsilon_i=\pm1,\ \sum_i\varepsilon_i=1$，有
$$
    \frac1{D^3 g_D^*}\sum_{t\in\mathcal A_{D,s-2r}}
         C\!\left(\sum_i 2\varepsilon_i x_i-0-t\right)
                    \lesssim_m B(l)^m Z_s .                        \tag{5}
$$
此处 $-0$ 是原点的一枚负标签。说明[逐腿权递推](../../large-charge/tensorhardy.md#从标签交换到逐腿权)怎样保留完整远端费用。

普通端 $0$ 及双荷中心统一取辅助尺度参数 $l$。记 $d_*=D(l)=\sqrt{g(\lfloor l/4\rfloor)}$，$D(l)$ 在这里是[逐腿权](envelope.md)而 $D$ 单独表示远端距离。对每枚双荷用同一辅助距离 $h\le l/64$，$A_*=g(h)$，将有辅助腿的双荷费用取为 $C_\rho B(h)$，足以控制 $b_{h/64}$。无辅助腿的费用为 $C_\rho B(h)d_*/\sqrt{A_*}\lesssim B(l)$，由[选距 (5)](envelope.md#分离多点)。普通近端付 $d_*$，在递推中与双荷同中心的普通辅助腿可付 $\sqrt{A_*}$。

远端 $t$ 只付 $g_D^*/d_*$，并在**第一次实际使用其费用时**允许多付 $Z_s$。理由如下。

* 与任何一枚普通腿配对时，这条腿距 $t$ 为 $D$ 的固定倍数，二点至多 $C g_D^*$，另一枚普通腿的权至少 $d_*$。
* 在单双荷三点 $H_{pt}(x)$ 中，近端 $p$ 是原点、另一中心或辅助点。故 $h\le |p-x|\le 5r\le s$。在 $t$ 上作 $D^{-3}$ 倍求和，按 $Z_s$ 的定义，至多为 $C Z_s g_D^* B(|p-x|)\le C Z_s g_D^* B(h)$，正由三份权支付。确实 $|x|\le2r$，故平移后的 $t-x$ 属于 $\mathcal A_{D,s-4r}\subset\mathcal A_{D,|p-x|}$，用到 $s\ge9r$。每次递推在更短的近腿上保留更宽的远壳，远端费用 $g_D^*$ 始终不变。
* 递推唯一特别的双荷输出 $C(2x_i-v_i-2x_j+v_j)$ 只含辅助偶极两端。它的反射估计和偶极分母均不涉及 $t$。凡有交换，新增标签都来自这些偶极。$t$ 只在一份输出中，任何分支终止后，含 $t$ 的因子只有一个，其余因子及全部分母与 $t$ 无关。因此可先将整棵有限递推展开再作上述一次平均。不会对两个已经各自平均过的因子再取乘积。

这些替换不影响孤腿与带辅助腿的计数。$0,t$ 两根原始腿合付 $g_D^*$，另只有一次 $Z_s$，得到 (5)。若 $l$ 有界，可拆掉所有双荷，普通配对中含 $t$ 的一条仍付 $C g_D^*$，其余因子有界且 $B(l)$ 有正下界。

## 普通桥分格

在有限图逼近中以 $\mu_{0t}$ 表两枚第一实色外腿的普通开链测度，除真空配分，质量 $G(t)/2$。置
$$
     d\nu=\frac1{D^3 g_D^*}\sum_{t\in\mathcal A_{D,s-2r}}d\mu_{0t},\qquad
     P_x=\frac{\#\{\text{开链在 }x\text{ 的接合}\}}
                    {N+2\#\{\text{全部配对在 }x\text{ 的接合}\}} .
$$
分母中 $N$ 为分量数。极限中 $\nu$ 总质量有界。由[一访和多访 (3)–(4)](../../large-charge/orderhit.md#单链的次序恒等式)，
$$
       \lim_{\rm vol}\int\sum_{\mathcal D}P_x\,d\nu
                                =r^3\mathcal M(r,D)/8,\qquad
       \limsup_{\rm vol}\int\prod_{i=1}^m P_{x_i}\,d\nu
                                  \lesssim_m B(l)^m Z_s
$$
于 (5) 的各组位置。后一式将交替换色后的各个 $s^1s^2$ 写成 $(z^2-\bar z^2)/(4\mathrm i)$，两外端各展开一次。因 $m$ 为奇数，总荷守恒只剩 (5) 及共轭项。整个论证先固定位置与尺度取热力学极限。

简记 $T_A=\sum_{A\cap\mathcal D}P_x$，取大二进整数 $L$，$q=L^j\le r/16$，记 $F(q)$ 为按边长 $q$ 的嵌套分格求和的 $\limsup_{\rm vol}\sum_A\int T_A^m\,d\nu$。在每胞按 $P_x/T_A$ 独立抽 $m$ 点。若互距至少 $q/L$ 的概率不到一半，必有一个直接子胞承担至少 $1/(54m^2)$ 的质量。否则用上面的分离估计，得到
$$
 F(q)\le (54m^2)^m F(q/L)
              + C_{m,L}\,r^3 q^{3m-3} B(r)^m(r/q)^{\rho m} Z_s.
$$
底层 $F(1)\lesssim r^3$，因 $P_x\le1/2$。取 $L$ 使 $(54m^2)^m<L^{m(3-\rho)-3}$。迭代至最大的 $q$，利用 $B(r)\ge b_1 r^{-\rho}$ 和最上层只有 $O_L(1)$ 个格胞，得到 $\limsup_{\rm vol}\int T_{\mathcal D}^m\,d\nu\lesssim (r^3B(r))^m Z_s$。Hölder 即给 (4)。

将 (4) 代入 (3) 的平均，由 $g(s)B(r)/A\lesssim B(s)$，得到对该 $s$ 的比值上界 $C(1+Z_s^{1/m})$。对所有更小近距重复，用 $Z_{s'}\le Z_s$ 得 $Z_s\le C(1+Z_s^{1/m})$，即 (1)。将 $g_D^*$ 放大为 $C a_D$，对固定倍率远壳取有限覆盖，近距可比的一部分用逐点界，即得放宽版本。

最后由 (1) 在 $x$ 处按两端距离分壳，有
$$
          \sum_{u,v\in Q_R} H_{uv}(x)
              \lesssim\sum_{D\le 4R} X_D\sum_{s\le D}s^3B(s)
              \lesssim X_R R^3 B(R).
$$
两重和只取二进半径，末步用 $\rho<3$。普通窗分母平方与 $R^3 X_R$ 可比，于是得到 (2) 首项。再将 $2^{3j}B(2^j)^2$ 的最大值放大为和，用 $2\rho>3$ 作几何求和及[轴值和比较 (6)](../../large-charge/tensorhardy.md#轴值和与盒内和)即得末项。
