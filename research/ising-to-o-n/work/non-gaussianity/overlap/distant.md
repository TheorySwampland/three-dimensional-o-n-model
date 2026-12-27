# 在首达以后从任一远处真点另开一桥

**研究推导，待复核。** [未加权整桥的首根公式](persistent.md)中，若辅助桥的一端改成真点，仅用同窗的有号反向实场就不再够用。下面给出所需的另一项，恰是一份直接接合桥的末图配分。在真首达报告前方以[活动端和一枚真格点](../fock/active.md#活动腿公式)读取即可。

## 一根弱起腿

采用[一桥的有限图列](persistent.md#有限图列)的单轴单位、$r>0$、$b=y/r$、$P(s),Q(s),G,a$，假定该页 (1)，$a>0$。另取非负窗 $x$，不要求 $V(x,x)$ 有界。设有 $p,c\ge0$，在复紧集
$$
 \begin{aligned}
   \langle X_x e^{tX_f}\rangle/t
                    &\longrightarrow e^{Gs}\big(p(1+a s)+a c\big),\\
   \langle Y_xY_b e^{tX_f}\rangle
                    &\longrightarrow c\, e^{Gs},\qquad t^2=2s .
 \end{aligned}                                                       \tag{1}
$$
这里 $X,Y$ 是正交实色。$c=0$ 时允许直接腿响应退化。令 $\mu$ 为未归一的 $x\to f$ 整桥，$Z=V_\Gamma(b,f)$，后表 $P_\Gamma,D_\Gamma$ 用[原单位](persistent.md#有限图列)。则
$$
 \boxed{\begin{aligned}
       \|\mu\|&\to p+a c,\quad \int Z\,d\mu\to p,\quad
                     Z^2\ \text{一致可积},\\
       P_\Gamma(s)&=e^{Gs}(1+a Zs)+o_\mu(1),\\
       D_\Gamma(s)&=Z e^{Gs}+o_\mu(1).
 \end{aligned}}                                                      \tag{2}
$$
误差在复紧集上一致依测度成立。任一极限测度 $\lambda$ 上，
$$
          \boxed{\quad
              \int\frac{(1-Z)^2}{1+a s Z}\,d\lambda
                        \le c(a+1/s),\qquad
                              \lambda\{0\}\le a c .
                 \quad}                                            \tag{3}
$$
这些式子没有按新增桥后 $y$ 的续走质量筛选。

## 有号探针留下的直接桥项

在纵场 $tf$ 下以 $K,C$ 表横向二点及纵向协方差，置 $D=K-C$，均用探针的实际单位。$\partial_v$ 指在该纵场上再加 $u v$ 后对 $u$ 在零处求导。[一根弱腿的有号反向实场](../arrival/linear.md#一根弱腿的两场亲和度)给
$$
      \int\frac{P_\Gamma(s)}{P(s)}
         (K_\Gamma(f,g)-K(f,g))^2\,d\mu
                        \le -2t^{-3}\partial_g K(x,g).             \tag{4}
$$
其右侧非负。任取非负 $j$，
$$
        \partial_j K(x,j)=t R(x,j;j,f)-tK(x,j)K(j,f),
$$
其中 $R$ 是外腿 $x,j$ 接成一条桥、另外 $j,f$ 接成一条桥，末图保留原实场的质量，按当前场配分归一。对横向二点分子求纵向导数，纵轴 $j$ 只能接到一根场腿，故有此式，$R\ge0$。另有
$\partial_v K(x,f)=-D(x,v)/t$，由同时转动给出。

取 $g=f-a b$。按[消失的有号方向](persistent.md#消失的有号方向)，$D(g,g)\to0$，而 $0\le D(x,x)\le t^2 K(x,f)^2=O(1)$，故 $\partial_g K(x,f)\to0$。这里 $D$ 的半正定性正是[同窗的有号界](../plateau/current.md#带场的二次型界)。由 (1) 及其一阶导数，
$$
          K(x,b)\to c/(1+a s),\qquad
            \partial_f K(x,b)\to -t a c/(1+a s)^2 .
$$
又有 $K(b,f)\to(1+a s)^{-1}$。于是
$$
 \begin{aligned}
       0\le-\partial_g K(x,g)
         &=a\{\partial_f K(x,b)-a\partial_b K(x,b)\}+o(1)\\
         &=-a^2 t R(x,b;b,f)+o(1)\le o(1).
 \end{aligned}                                                       \tag{5}
$$
这一项相消是使用第二份 (1) 的地方，也说明所写指定配对本身趋零。

前述 (4) 在此方向上的右侧趋零，故可原样使用[去掉高斯因子的证明](persistent.md#扣去高斯项后仍为非负级数)。说明需要的矩。指定桥插入使
$$
             \int P_\Gamma(s)\,d\mu
                         =\langle X_x e^{t X_f}\rangle/t .
$$
由 (1) 右端有界，故后表方差有全部固定阶矩。用 (5) 在 (4) 中的消失和单腿交错，如[紧性步骤](persistent.md#紧性)，$Z^2$ 一致可积。极限仍有 $P_\infty'-G P_\infty=aD_\infty$，所以 $P_\infty e^{-Gs}$ 的系数非负。现在其未归一平均为 $p(1+a s)+a c$，仍只一次。故 (2) 成立，且按一次项给出 $\int Z\,d\lambda=p$。在 (4) 改用 $g=b$，右侧至多 $K(x,b)K(b,f)/s$。代入 (2) 取下极限，即得 (3)。

## 再保留一枚外点

另取非负探针 $j$，假定 $\sup V(j,f)<\infty$ 且
$$
                \limsup_{\rm 图列} K_s(x,j)<\infty\quad(s>0),
                   \qquad
                \lim_{s\to\infty}\frac1s\limsup_{\rm 图列}K_s(x,j)=0 .
$$
这里 $K_s$ 代表场 $t f$ 下的二点。沿子列令
$$
                K(j,f)\longrightarrow p_j+d_j/(1+a s)
$$
于每个固定 $s>0$，$p_j,d_j\ge0$，总可由交错做到。则在 (2) 的共同聚点，
$$
 \boxed{\qquad
    Z>0\quad\Longrightarrow\quad
            K_\Gamma(j,f)=p_j+(V_\Gamma(j,f)-p_j)/(1+a Zs),
                        \qquad V_\Gamma(j,f)\ge p_j .
       \qquad}                                                      \tag{6}
$$
因为 (4) 的右侧在此时至多 $K_s(x,j)V(j,f)/s$，其中 $K_s(j,f)\le V(j,f)$ 来自[单腿交错](../traceaxis/tilt.md#与普通源相同的交错)。先在 $s=1$ 用单腿交错及 $P_\Gamma(1)\gtrsim (1+V_\Gamma(f,f))^2$，得 $V_\Gamma(j,f)$ 的二阶矩有界。按[强场背景 (1)](background.md#每一条未加权整桥上的公式)的论证取极限，令 $s\to\infty$ 即得 (6)。不需要 $V(j,j)$ 有界。当 $j=x$ 且 $x$ 是一处弱真点时，所需的 $K_s(x,x)$ 上界通常不成立。

## 首达真点的选取

三维零场最近邻单位球面，固定整数 $N\ge3$，偶周期磁化率端点的原温度周期热力学极限，假定 W，取 $3/2<\rho<2$ 宽二荷纪录和共同分离子列。按[首达报告](parity.md#一份偶律及两种非负权)从 $w$ 读至入点 $i$，取 $f=h=\theta w$，$b$ 是 $i$ 到 $h$ 的归一入点。限制在 $a$ 有固定正底的报告上取确定性候选列。$x$ 可在读完该报告后选在开正侧内一座给定紧区，和 $h$ 支撑有正距离，用磁单位 $\sqrt{2/g_R}\,s_x$。则
$$
                        p=(G*h)(x),\qquad c=\ell(x)
$$
按相应极限位置及响应读取。事实上 (1) 第一项是[一处球谐公式 (1)](../fock/charge.md#结论)的单次式，第二项是[有活动端的同阶公式](../fock/active.md#活动腿公式)把两条固定腿放在同一横向实轴的结果。此时两腿与纵向实场的收缩均为零，只能彼此相接，保留的正是 $c$。所有输入均在未动侧先选点，(2)–(3) 在首达报告及新增桥上依次使用，首达报告只需去掉原桥概率趋零的部分。

若把 $f$ 放大为还支配其它正侧光滑窗的罩窗，要求这些窗与选点紧区仍分离，便可在[一组窗的方向论证](vanish.md#一条整桥后的方向)中用 $x\to u$ 代替 $u\to u$。具体地，在任一正组合 $u\ge f$ 上将 $b$ 再除以 $\ell(u)$，(1) 中 $G,a,p,c$ 依次为 $G(u,u),a\ell(u)^2,(G*u)(x),\ell(x)/\ell(u)$。因此相同的 $Z$ 同时给所有这些磁窗的 (2)，二次项相应换成 $aZ\ell(u)^2$，包括 $Z=0$ 部分。这里 $Z$ 始终按起先的 $h$ 定义，放大窗后由同一比例比较换回。
