# 连续有序侧的点荷、刚度与联合长波极限

**研究推导，待复核。** 这里用原齐次 GG 的[热场和磁通联合端点](../current/unique.md#结论)，格距去掉后再作长波伸缩。还会辨认允许与格距一起变化的部分。令 $c_e=e/(2\pi)$，磁通 $J$ 用单位电荷约定除以 $2\pi$，动能单位的场为 $Y=J/c_e$。固定物理质量平方平移 $t$，取任一侧 $\sigma\in\{-,+\}$，压强 $P$ 可微时两侧相同。

## 点荷的有序判据

令 $S_b(x)$ 为 $t\sigma$ 下逐点乘 $\mathcal Z_{b,N}$ 得到的分离二点，荷为 $b,-b$，位置 $0,x$。用[逐点乘子](plateau.md#结论)，保留 Coulomb 交叉项。设 $a_0=1$，对非零 $b$ 定义
$$
             a_b^2=a_b(t\sigma)^2=\lim_{|x|\to\infty} S_b(x),
                      \qquad a_b\ge0 .
$$
极限存在，且有以下性质。

* $a_{-b}=a_b$。对每个 $b$，振幅关于 $t$ 不减，两端分别是相应单侧极限。全部 $a_b>0$ 的标号组成 $\mathbb Z$ 的子群。存在同一个有限 $t_0$，使 $t\ge t_0$ 时两侧的子群都是 $\mathbb Z$。
* 取任意逐层单侧真空序列，$t_N\to t$，其连续极限为所选端点。该句用[联合收敛 (1)](../current/unique.md#结论)，例如在 $P$ 可微点无需挑列。
    则每个定标点荷的不变振幅 $A_{b,N}$ 收敛到 $a_b$，相应二点 $S_{b,N}(x_N)\to a_b^2$ 对所有物理点距 $|x_N|\to\infty$ 成立。
* 记 $U_N$ 为该层动能归一磁通的[零动量系数](../current/zone.md#结论)，$w$ 为所取连续真空中同一单位的 Maxwell 留数。绝对常数 $C$ 给出
    $$
      \boxed{\qquad b^2 a_b^2
         \le C c_e^2 (\liminf_N U_N)
                           \inf_{r>0} r\big(S_b(r e_1)-a_b^2\big),
                  \qquad \limsup_N U_N\le w .
            \qquad}                                                  \tag{1}
    $$
    因而任一 $b\ne0$ 有 $a_b>0$ 即有 $w>0$，且定层的全频横向方差系数有统一正下界。未从 $w>0$ 推出 $a_1>0$。

**证明。** 由[分离预测 (3)](../diagonal/lock.md#从分离值控制更远处)上界的证明，用 $S_{b,N}$ 记逐点定标后的二点，格点向量 $x$ 先按格步计，任意正整数 $l$ 均有
$$
     |S_{b,N}(x)-A_{b,N}^2|
       \le C\,\frac{l}{|x|}\big(S_{b,N}(2l e_1)-A_{b,N}^2\big),
                        \qquad |x|\ge C l .                        \tag{2}
$$
这里 $C$ 不依赖荷和参数，因为标号只通过自身的反射范数进入预测。取 $l=\lceil1/\epsilon\rceil$，由[任意位置上界](../bound/chess.md)知括号项在质量紧段上有界，未用高质量下界。故 $A_{b,N}^2$ 有界，且其任一聚点都与 $S_b(x)$ 相差至多 $C_b/|x|$，$|x|$ 以物理长度计且充分大。令 $|x|\to\infty$ 得极限及共同变化结论。由[质量序](../lattice/pressure.md#两个物质参数的符号)，分离值不减，因而平台不减。上述逼近在质量紧段一致，故单侧值也传给平台。

若 $a_b>0$，在每个充分细的固定层有平台。以 $|x|\to\infty$ 的[定层渐近 (1)](../diagonal/decay.md#结论)代入 (2)。它所用的 $U$ 为 $c_e^2\epsilon U_N$，故
$$
        b^2 A_{b,N}^2
             \le C c_e^2 U_N\,\epsilon l
                       \big(S_{b,N}(2l e_1)-A_{b,N}^2\big) .
$$
取 $2\epsilon l\to r>0$，沿 $U_N$ 的下极限列传递，再取 $r$ 的下确界。$a_b=0$ 时右端非负。第二条不等式用[固定窗极限 (3)](../current/floor.md#结论)并在所选真空送长波。最后用[全频下界 (2)](../current/zone.md#结论)即得 (1) 的推论。

对有限列 $b_i$，若每个 $a_{b_i}>0$，置 $b=\sum_i b_i$，只需处理 $b\ne0$。采用[同总荷交换](exchange.md#同一质量门槛)的证明，将 $q$ 取相距趋于无穷的 $b,-b$。两处参考表 $p_j$ 分别取物理间距至少 $D_0$ 的 $(b_i)$ 与 $(-b_i)$。取 $D_0$ 充分大但固定，[相位因子化](plateau.md#结论)仍给该页的条件 (3)。其后按原式 (5) 交换，两个参考盒所需的常数只依赖固定荷表和 $D_0$。由此得任意远距列 $S_{b,N}$ 的统一正下界，故 $a_b>0$。单位荷在 $t\ge t_0$ 时两端均正由[单位点平台](../diagonal/platform.md#量词与归一化)得到，这里把该处门槛稍增，以覆盖从左趋近。

## 有序侧的联合对应

设 $a_1>0$。给定固定整数 $b_i$，在连续原 GG 中用 $\mathcal M_{\boldsymbol b,t\sigma}(\boldsymbol y;0,h)$ 表[带真磁通的分离点响应 (2)](../current/unique.md#结论)，总荷非零时按零读。取
$$
             \lambda\to\infty,\qquad
             \sigma_g=c_e^2 w,\qquad L=\lambda/\sigma_g,
             \qquad h_{\lambda}(x)=\frac{h(x/L)}{\sqrt\lambda L}.
$$
位置 $\boldsymbol y$ 的最小物理间距趋于无穷，与 $L$ 无其它限制。对任意有限组光滑紧支流窗的复系数紧集一致，含全部固定次导数，有
$$
      \boxed{\quad
        \frac{\mathcal M_{\boldsymbol b,t\sigma}
                      (\boldsymbol y;0,h_\lambda)}{\prod_i a_{b_i}}
              \longrightarrow
            \mathbf1_{\sum_i b_i=0}\exp[-(h,P_T h)/2] .
      \quad}                                                       \tag{3}
$$
这里内积用双线性延拓。按[有序 XY 的同一读法](ordered.md#联合读数)，取任意固定的有正齐向磁化的自由 XY，$\sigma_s=\rho_\beta$，$L_s=\lambda/\sigma_s$，磁荷换作相应整数角角色，分母用该层的自发振幅，磁通用 Fourier 净流。其极限正是 (3)。所以这些读数共同实现一枚均匀圆周角的各次幂和独立的横向白噪声。若只要求取子群中所有非零平台的标号，且子群非平凡，结论和证明均不变。

**证明。** 对任意趋于无穷的 $\lambda$ 序列，先对原 GG 取一列实现所选端点的逐层单侧真空。在每个给定的 $\lambda$ 和位置表上先去格距，[因子化](remote.md#结论)的证明所需点距与流窗都可固定。沿对角选择格距使当前分离响应、真空响应与连续值相差趋零，位置误差也趋零。由该页 (1)，(3) 左边与不含荷的真空特征函数之差趋零，因 $A_{b_i,N}\to a_{b_i}>0$。
真空按[单侧长波定理](../current/boost.md#结论)，$J(h_\lambda)$ 的极限是
$$
                    (c_e/\sqrt{\sigma_g})\sqrt w\,W(P_T h)
                                   =W(P_T h) .
$$
两步均含固定阶导数，成证。这个次序无需假定固定层留数收敛。

## 同时改变格距和波长

沿上述实现列，若 $U_N\to w$，则 (3) 对 $\epsilon\to0$ 和 $L\to\infty$ 的任意相对速度也成立，左边改用逐点 $\mathcal Z_{b_i,N}$ 重标的格点响应。反之，若要求每条共同变化列都成立，仅取无荷二点即要求 $U_N\to w$，只要在每层把 $L$ 取到已逼近[定层长波律 (3)](../current/zone.md#结论)。

说明充分性。由[全频比较 (4)](../current/zone.md#结论)，所有动量的横向系数皆不低于 $w-o(1)$。为取上界，对某一分量 $i$ 用[轴向序](../current/zone.md#各分量在原点以外的连续性)，其乘子 $\Sigma_{ii}(p)$ 不大于 $f_i(p_{\ne i})=\Sigma_{ii}(0,p_{\ne i})$，后者随两分量绝对值分别不减。任取固定 $\delta>0$，在 $|p|_\infty<\epsilon\delta$ 内可用 $f_i(\epsilon\delta,\epsilon\delta)$ 作上界。
由[任意长波乘子的形状 (7)](../current/zone.md#沿任意长波尺度取极限)及该处的离原点局部一致收敛，以 $1/\epsilon$ 为格步伸缩比时，该上界趋于连续磁通乘子在模长 $\sqrt 2\delta$ 的横向系数。令 $\delta\downarrow0$ 得 $w$。再用同一结论于伸缩比 $L/\epsilon$，所得任一聚点在 $p_i=0$ 的第 $i$ 个分量也至多 $w$，故全乘子恒为 $wP_T$。由该处的聚簇及全律分类，真空极限确为确定方差的高斯律。把中点取值换成线平均，在动能归一的二阶测试范数中误差为 $O_h(\epsilon/L)$。再用[任意相对速度的因子化](remote.md#结论)即证充分性。

以上条件只涉及无荷二点。一般情况下 (1) 给出正下界，未证明该下界等于上界。这里的联合对应限于有序侧的首个长波极限，未将两个模型在有限波长或临界尺度的带荷核认同。
