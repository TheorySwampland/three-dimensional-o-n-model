# 将穿面整数通量指定到许多分离格子

研究推导，待复核。[余数](residue.md)中只给固定模数时，可以同时取非常多的格子。这里改为对一份物理流指定**精确整数**。在假设开温带中的典型截面，甚至能在越来越多的分离格子上同时指定穿越净数，把这张面在其它位置的总净穿越强制为零，而不显著降低两点读数。这里的约束是带号和，不能替换为删去其它位置的穿面边。

## 全格局部估计

固定三维最近邻零场 XY 的 $0<\beta\le\beta_c$，取全格自由流和同一张坐标半整面。令 $L\to\infty$，在横平面取 $m$ 个位移任意的边长 $L$ 格点方块 $B_j$。各方块不交，并要求相异两块没有一对横平面近邻点。记 $I=(I_j)$ 为各方块入面边的净数表，定向一律从左到右。对任意有限支撑中性荷 $p$，记
$$
       V=\mathbb E_0 II^{\mathsf T},\qquad
       D=\mathbb E_p II^{\mathsf T}-V .
$$
荷表、格子数和位置都可以随 $L$ 改变。存在 $\alpha>0$ 使只要 $m\le L^\alpha$，便有
$$
 \boxed{\begin{aligned}
     &c L\,\mathbf1\preceq V\preceq C L\,\mathbf1,\\
     &\Pr_0(I=b)=
        \frac{\exp(-b^{\mathsf T}V^{-1}b/2)+o(1)}
             {\sqrt{\det(2\pi V)}}\qquad(b\in\mathbb Z^m),\\
     &\sqrt{\det(2\pi V)}\,\sup_b
         |\Pr_p(I=b)-\Pr_0(I=b)|
           \le C\left(\frac{\operatorname{Tr}D}L\right)^{1/4}
                           +o(1).
 \end{aligned}}                                                       \tag{1}
$$
第一行的 $\mathbf1$ 是单位阵。所有 $o(1)$ 对所列各项一致。特别在 $\operatorname{Tr}D=o(L)$ 且 $\|b\|_2^2=O(L)$ 时，给定的有源概率和真空概率之比趋一。这里是对整个向量取一个相对误差。

## 多维小角

对 $t\in[-\pi,\pi]^m$ 写 $A(t)=\mathbb E_0 e^{\mathrm i t\cdot I}$，令 $u_i=t_j$ 当 $i\in B_j$，其余位置取零。由[穿面净数的成对式](perimeter.md#真空二阶矩的局部近似)，
$$
          t^{\mathsf T}Vt=\frac12\sum_{i\ne k}
                             [-K(i,k)](u_i-u_k)^2 .
$$
上界 $\le CL\|t\|_2^2$ 由逐格的方差界及
$(u_i-u_k)^2\le 2\sum_j t_j^2(\mathbf1_{B_j}(i)-\mathbf1_{B_j}(k))^2$。每格的周边与空白处相邻。由单位方圈法，对应格子 $j$ 的每个方圈给相位 $t_j$ 或其负值。在所有这些方圈的有界度相交图上用固定种数着色，取一色使权 $1-\cos(t_j)$ 的总和至少为固定比例。故
$$
           e^{-t^{\mathsf T}Vt/2}\le A(t)
                         \le e^{-c L\|t\|_2^2}.
                                                                    \tag{2}
$$
左边仍由真空倍角式。这也给出了方差下界。

尚有某个 $\nu>0$ 使在 $\|t\|_\infty\le1$ 时
$$
          0\le \log A(t)+\tfrac12 t^{\mathsf T}Vt
                 \le C L\|t\|_2^2\,\|t\|_\infty^\nu .               \tag{3}
$$
给出格子数增长时的核对。令 $u=\|t\|_\infty>0$，用边长 $l=\lceil 16 u^{-1/4}\rceil$ 的小方块划分平面，法向两边各保留 $l$ 层。对整个二次型选一个共同平移。上页[删块误差 (4)](perimeter.md#真空二阶矩的局部近似)的证明对每个坏位置对的费用改乘 $(u_i-u_k)^2$，按上面的指标差平方界分项，在平均平移前后均可对 $j$ 求和。故选定平移后方差损失至多 $C L l^{-\kappa}\|t\|_2^2$。

每个小盒中把穿面表减去一个常数不改读数。只对表在该小块中不恒定的盒子付费。令 $u_*$ 为这块中取到的 $|t_j|$ 最大值。由小盒上入面边数至多 $l^2$，以相位尺度 $1/(lu_*)$ 作[纯虚平移](perimeter.md#真空相位)，得读数的四阶矩至多 $C l^4 u_*^4$。若某个格子在此块取到相应最大值，则该格不覆盖整块，故至少有一条该格边界在块内。于是所有非恒定块的 $u_*^4$ 之和至多 $4L\sum_j t_j^4$。分别对小盒使用四阶余项，把结果相加，(3) 的误差可取
$$
                CL\|t\|_2^2(l^{-\kappa}+l^4 u^2).
$$
这就证明了 (3)。

## 有源小角和逐项反演

令 $B(t)=\mathbb E_p e^{\mathrm i t\cdot I}$，$r(t)=1-\Re B(t)/A(t)$。由[相位极化](perimeter.md#有源比较)有 $|B(t)|\le A(t)$，$0\le r(t)\le2$。只使用一次倍角，在 $0\le s\le1$，
$$
 \left|\frac{d}{ds}r(st)\right|
       \le \sqrt{t^{\mathsf T}Dt}\,
                          \frac{\sqrt{A(2st)}}{A(st)^2}.
$$
因为 $D$ 是正半定的，结合 (2)、(3) 即得，在 $\|t\|_\infty\le1/2$ 时
$$
 |B(t)-A(t)|\le \sqrt{2r(t)}\,A(t)
           \le C(t^{\mathsf T}Dt)^{1/4}
                  \exp\{-t^{\mathsf T}Vt/2+C L\|t\|_2^2\|t\|_\infty^\nu\}.
                                                                    \tag{4}
$$

选 $\alpha>0$ 满足 $\alpha(1+\nu/2)<\nu/2$。只在
$\|t\|_2^2\le C_1(m+\log L)/L$ 内使用 (3)、(4)，此时两个式子中共同的误差指数为 $o(1)$。其余区域直接用 (2)，将积分延伸到 $\mathbb R^m$。乘上 $\sqrt{\det(2\pi V)}(2\pi)^{-m}$ 后，尾积分上界为
$$
              C_2^m e^{-c C_1(m+\log L)/2}=o(1)
$$
只须取 $C_1$ 足够大。正态核本身的尾积分也如此。于是 Fourier 反演时，误差取绝对值后，真空项直接给 (1) 的第二行。有源项的比较至多是同一正态积分下 $(t^{\mathsf T}Dt)^{1/4}$ 的期望乘固定常数再加 $o(1)$，此处 $t$ 的协方差为 $V^{-1}$。用 Jensen 及方差下界即证 (1) 第三行。

## 有限截面的强制读数

取[上页的温度预算情形](local-limit.md#中间温带内任意次线性幂的孔径)，$x=0,\ y=4R e_1,\ p=x-y$，$L=\lfloor R^\eta\rfloor$，$0<\eta<1$ 固定，$R$ 二进。各层选择上述分离格子，使其位于 $Q_{R^2}$ 内且 $m\le L^\alpha$，不依赖实际流抽样。对候选温带中几乎每个 $\beta$，均匀选层时
$$
                \mathbb E_{\rm 层}\operatorname{Tr}D/L
                   \lesssim_\beta (L/R)\log^C R=o(1).
$$
所以除去比例趋零的层号，(1) 给出上述全部有源概率比较。

先固定 $R$ 和这些层号，取足够大自由盒，在其内对物理整数流附加实线性约束
$$
              I_j=b_j Q,\qquad 1\le j\le m,
$$
其中 $Q$ 是盒内整个切面的总净数，$b_j$ 是确定的整数，$\sum_j b_j=1,\ \sum_j b_j^2=O(L)$。把这一约束同时用于有源和无源配分，记所得比值为 $G^b(x,y)$。因 $Q$ 在两种图中分别恒为 $1,0$，有
$$
  \boxed{\qquad
          \lim_{\Lambda\uparrow\mathbb Z^3}
                    G^b_\Lambda(x,y)/G_\Lambda(x,y)
             =\exp(-b^{\mathsf T}V^{-1}b/2)+o(1).
       \qquad}                                                       \tag{5}
$$
右侧余项在 $R\to\infty$ 时消失。可取任意一格的 $b_j=1$，其余全零。此时在这道截面上将所有穿越净数交给任一指定格子，点积损失为 $o(1)$ 的相对量。也允许用正负两种大整数，代价按 (5) 计算。证明只须用 $G^b_\Lambda/G_\Lambda=\Pr_{p,\Lambda}(I=b)/\Pr_{0,\Lambda}(I=0)$ 并先传自由极限。

这些线性约束本身仍保留[相位模型中的非负温度响应](../erosion/phase.md#有限图上的相位)。确实每个约束可以先用 $\exp[-t(I_j-b_j Q)^2]$ 加入，随后送 $t\to\infty$。因此可以在同一盒内做额外的温度比较。这里尚未推广到同时指定所有层号，且 (5) 不要求配对开迹亲自经过指定格子，因为闭迹也能承担不同格子之间的净数差。
