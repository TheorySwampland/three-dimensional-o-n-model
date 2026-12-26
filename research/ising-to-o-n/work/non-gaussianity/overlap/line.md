# 每处精确留一条实直线时，所有普通步都支付夹角

**研究推导，待复核。** [转向损失](turn.md)用于有噪声的实报告。当每个位置都只剩固定的一条直线时，可以先降到符号图，得到每个实际格步的完整内积和两端的精确投影因子。还允许在已经读出的正交分量中选择其余平面内的方向。

## 条件符号路

任意有限零场铁磁图，单位球面 $s_i\in\mathbb R^N$，$N\ge2$，$q_i=\sqrt2s_i$。令 $u_i$ 为每个位置的固定实单位列，不要求各处相同。给出
$$
           \mathcal F=\sigma((I-u_i u_i^\top)q_i:\text{全部 }i).
$$
记 $\mu_{xy}$ 为初图中从 $x$ 到 $y$ 的[普通桥 (1)](turn.md#路上的轴)，含停留时间。则对任意两枚实列 $a,b$，
$$
 \boxed{\quad
  \mathbb E\left|\operatorname{Cov}
                (a^\top q_x,b^\top q_y\mid\mathcal F)\right|
       \le |a^\top u_x|\,|b^\top u_y|
              \int\prod_{ij\in\gamma}|u_i^\top u_j|\,d\mu_{xy}.
       \quad}                                                      \tag{1}
$$
乘积按实际步数，含重复。

给定报告，写 $s_i=w_i+\sigma_i r_i u_i$，$w_i\perp u_i$，$r_i=\sqrt{1-|w_i|^2}$。单点先验分解成公平符号 $\sigma_i$ 和 $c_N(1-|w_i|^2)^{-1/2}dw_i$，$|w_i|<1$。给定各 $w$ 后，符号作用的边强为 $J_{ij}r_i r_j u_i^\top u_j$，另有实场及常数项。按[$N=1$ 的实场比较](../../continuity/real-wick.md#被标记的一条路)，标记路的每条边可以用绝对值，上界还保留符号余图的实际配分。两端加 $r_x,r_y$，并只取隐藏方向上的投影。

在访问位置 $i$ 有 $k_i$ 次停留。各步半径及两端因子合计 $r_i^{2k_i}$，把每次停留单位时间乘以 $r_i^2$，这些因子正好消去。按[实际时间](../traceaxis/active.md#普通链的绝对时间)，$N=1$ 的权为 $(1-T_i/r_i^2)^{-1/2}$，余符号的剩余长度为 $\sqrt{r_i^2-T_i}$。此处也可对符号先验直接用
$$
         \int_{t_j\ge0,\,\sum_{j=1}^{k_i}t_j\le1}
                (1-\textstyle\sum_j t_j)^{-1/2}\prod_j dt_j
                   =\Gamma(1/2)/\Gamma(k_i+1/2)
$$
及余符号的偶次幂逐项核对。未报告端为 $q$ 单位，故路边取 $J_{ij}|u_i^\top u_j|/2$。

按真实报告边缘平均，符号配分的分母消去。将此处权和先验密度相乘，得到
$$
       c_N(1-T_i-|w_i|^2)^{-1/2}dw_i,\qquad |w_i|^2<1-T_i .
$$
写 $w_i=\sqrt{1-T_i}\,w_i'$，正好多出 $(1-T_i)^{N/2-1}$。原先的常数作用、实场和符号边相加即为余自旋
$$
        \sqrt{1-T_i}\left(w_i'+
                       \sigma_i\sqrt{1-|w_i'|^2}u_i\right)
$$
之间的原图耦合。符号求和及对 $w'$ 积分给出普通桥的余角配分，因此只在端点和路边多了 (1) 中所写的因子。这也说明积分时不能预先抹掉余符号边原有的正负号。

## 先看若干颜色

还可先给出固定子空间 $E$ 上各处的全部真实投影，$\dim E\le N-2$。然后以这些投影的任意可测函数选择 $u_i\in E^\perp$，再给出所有垂直于 $u_i$ 的分量。给定第一份资料就回到半径固定的低维球面，故条件版本的 (1) 使用该图的普通桥。若要全部积分回原图，先对 $\mu_{xy}$ 积分，再在这条桥的**余图**抽自旋计算 $u_i$。具体为
$$
  \mathbb E\big|\operatorname{Cov}
            (a^\top q_x,b^\top q_y\mid\mathcal F)\big|
    \le\int d\mu_{xy}(\gamma)\ \mathbb E^\gamma
         \left[ |a^\top u_x|\, |b^\top u_y|
                         \prod_{ij\in\gamma}|u_i^\top u_j|\right] .
                                                                    \tag{2}
$$

这里 $\mathbb E^\gamma$ 用含剩余半径的零场自旋，第一份投影也乘剩余半径。确实上述 $w$ 积分可先固定全部 $E$ 坐标，再对其余坐标用所选正交基。缩放 $w_i$ 时应先缩放 $E$ 坐标，给定它们以后其余坐标的测度仍是旋转不变的，依旧可用相应的正交基。故恢复的是余图律，且无选轴的 Jacobian 费用。

## 对一根共同轴求导

取固定正交单位列 $e,p$，记 $Z_i=e^\top q_i$、$X_i=p^\top q_i$。令 $\phi_i$ 为任意有界实数，可依赖前节的第一份投影，但要求 $e,p\in E^\perp$。取
$$
                   u_i=e\cos(\epsilon\phi_i)+p\sin(\epsilon\phi_i).
$$
记 $\mathcal F_0$ 为给出各点垂直于 $e$ 的坐标。按 $\mathcal F_0$ 作空轴的符号预测，
$$
 \begin{aligned}
       K_{xi}&=\mathbb E[Z_x Z_i\mid\mathcal F_0],\\
       R_x&=-\phi_x X_x+
          \sum_{\{i,j\}}\tfrac12J_{ij}(\phi_i-\phi_j)
                                     (K_{xi}X_j-K_{xj}X_i).
 \end{aligned}
$$
则
$$
   \boxed{\quad
     \mathbb E[R_xR_y]
       \ge \tfrac12\int d\mu_{xy}(\gamma)\,\mathbb E^\gamma
                  \left[\phi_x^2+\phi_y^2+
                            \sum_{ij\in\gamma}(\phi_i-\phi_j)^2\right].
        \quad}                                                      \tag{3}
$$
这是对两个任意端点的结论，允许 $x=y$。若 $\phi$ 点点相同，则取等。此时 $\phi$ 还可以是前节第一份资料的共同有界实函数。

事实上把各点的 $u_i$ 旋回 $e$，第一份资料不变。在原坐标中，$Z_i$ 的变化为 $-\phi_i X_i$，$X_i$ 的变化为 $\phi_i Z_i$。作用的一阶变化为
$$
           \sum_{\{i,j\}}\tfrac12J_{ij}
                        (\phi_i-\phi_j)(Z_i X_j-X_i Z_j).
$$
固定报告，基点 $\mathbb E[Z_x\mid\mathcal F_0]=0$，故旋转后相应的条件均值的一阶导数恰为 $R_x$。对应报告密度在零点连续，差商在固定有限图及有界 $\phi$ 下有统一界。

在 (2) 取 $a=b=e$，以未条件化的二点减去右边，除以 $\epsilon^2$ 即得 (3)。对路径可先用 Fatou；有限图的步数各阶矩也都有限，由普通时间单纯形的 Gamma 分母即可。共同 $\phi$ 时条件于第一份资料后使用全局旋转即证取等。

### 精确的余项

取 $\epsilon$ 充分小，所有条件符号的边强仍非负。记 $K^\epsilon$ 为给定报告后的未接场符号核，两端各取 $\sqrt2 r_i$ 的单位。令 $R^\circ(x,i;y,j)$ 为 $\epsilon=0$ 时在同一张条件符号图上读两条指定普通路的总质量，仍用带半径的同一单位。记
$$
       b_i=\sum_j\tfrac12 J_{ij}(\phi_i-\phi_j)X_j,\qquad
    D_{xy}(b,b)=K(x,b)K(y,b)-R^\circ(x,b;y,b).
$$
则 (3) 左边减右边**恰为**
$$
                               \mathbb E D_{xy}(b,b)\ \ge0 .         \tag{4}
$$
确实 $\epsilon$ 转动后，条件符号作用的线性项为 $\epsilon\sum_i b_i Z_i+O(\epsilon^3)$。按[场列的两路恒等式 (3)](../schur/gram.md#场张满后的检验)或直接求配对展开，$K^\epsilon$ 与实际符号协方差之差的二阶系数为 $D_{xy}(b,b)$；普通边强本身的变化在有场和标记两项中相同。再乘端点投影，它们在此差中只读零阶。对标记项积分时，(2) 证明中的边和端点均无须取绝对值，路径项恰为等式，故 (4) 成立。非负性亦可直接由条件实场比较在二阶给出。这里的余项在条件符号图上，参见[条件二维角图的两种转动](../frequency/conditional.md#有限图)中使用两根空轴的相关恒等式。

对确定的 $\phi$ 还有
$$
           \mathbb E[R_x X_j]=-\phi_j V(x,j),
             \qquad V(x,j)=\mathbb E Z_x Z_j .
$$
在转动前测得的可见坐标是 $X_j\cos(\epsilon\phi_j)-Z_j\sin(\epsilon\phi_j)$，将它与 $Z_x$ 配对求导即可。这一式给出了线性投影，(3)–(4) 没有把剩余非线性部分置零。
