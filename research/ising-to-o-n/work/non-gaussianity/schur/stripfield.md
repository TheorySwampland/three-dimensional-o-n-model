# 任意新增磁腿和可见单点对辅助预测的影响

**研究推导，待复核。** 延续[整数荷共用的可见预测](common.md)。辅助实场存在时，逐表比较也适用于已插入任意多磁腿的情形。对每处可见坐标的混合响应，除场强的倒数以外，还能保留一正一负两个局部角均值。两个均值的乘积至多为该处平面平方半径的条件均值。

## 有限图

取[真面上的同一有限图](common.md#有限图)，给定面上可见坐标，$s$ 为任意整数表。开侧允许额外实可见场，每点还可有关于可见坐标的非正二次势，均固定。$A$ 是任意有限枚 $z_g$ 或 $\bar z_g$ 的乘积，开侧非负窗 $g$ 可以各不相同。此处不加首段筛选。另取开侧非负非零窗 $h$ 和可见读数 $F=\sum_x a_x\cdot V_x$，$|a_x|\le h_x$。令 $t>0$，
$$
  H_A(s;y)=\psi_{A\exp(t(z_h+\bar z_h)+yF);s},\qquad
  \nu_y(B)=H_{AB}(s;y)/H_A(s;y).
$$
当 $y$ 为实时，$\nu_y$ 在可见坐标上是概率，$s$、$A$ 和 $t$ 省写。记
$$
     m_A^t(s;y)=\nu_y(F),\quad R_x^+=\nu_y(z_x),\quad
     R_x^-=\nu_y(\bar z_x),\quad D_x=\nu_y(V_x).
$$
撇号是 $y$ 导数。所有非负窗当作磁腿时均假定非零。以下在连通图且面半径为正时使用，系数的分母在实轴严格正。

对实 $y$、任意面位置 $i$ 和开侧磁窗 $g$，有
$$
 \boxed{\quad
  |m_A^t(s+\delta_i;y)-m_A^t(s;y)|,\quad
  |m_{A z_g^{(\pm)}}^t(s;y)-m_A^t(s;y)|
                                      \ \le\frac1{2t}.
      \quad}                                                       \tag{1}
$$
$z_g^{(+)}=z_g,\ z_g^{(-)}=\bar z_g$。每阶可见累积量之差也有相应的 $C_n t^{-n}$ 估计。

此外对任意开侧点 $x$，
$$
 \boxed{\begin{aligned}
   4t^2|D'_x|^2
      &\le \min_{\sigma=\pm1}
         (R_x^++\sigma 2t(R_x^+)')(R_x^- -\sigma 2t(R_x^-)')\\
      &\le R_x^+ R_x^-\le \nu_y(|z_x|^2)\le1 .
 \end{aligned}}                                                     \tag{2}
$$
特别，改变有限个开侧可见实场，每点的 Lipschitz 常数也是 $1/(2t)$，因为 $D'_x=\operatorname{Cov}_{\nu_y}(V_x,F)$。若另取点 $w$，则
$$
        4t^2|D'_x|\,|D'_w|\le
              \sqrt{\nu_y(z_x\bar z_w)\nu_y(z_w\bar z_x)} .          \tag{3}
$$

## 在源方向微分

沿用[辅助场的相位](common.md#相邻-laurent-系数)，令
$$
         |\phi|<\pi/2,\qquad |\operatorname{Im}y|<2t\cos\phi .
$$
给辅助场正负两部分分别乘 $e^{\mathrm i\phi},e^{-\mathrm i\phi}$。每枚预加磁腿 $A$ 都由[两独立荷源的逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)中的一个半平面方向微分取得。每次微分、特化及提取面系数后，仍是无零点逼近或零。和前引证明相同，实 $y$ 时极限非零，故条带内的比值均可定义。插入 $A$ 后第 $s$ 项所乘相位为
$$
           \exp\big(\mathrm i\phi(\textstyle\sum_j s_j-\deg A)\big)
$$
其中 $\deg A$ 是正腿数减负腿数。故相邻整数荷比值仍有[条带界 (2)](common.md#相邻-laurent-系数)。

再给一枚正磁腿 $z_g$ 引入变量 $u$，放入 $e^{u z_g}$。取 $u$ 在右半平面，清完面分母并取好 $A,s$ 后，对这个变量在零点的对数导数实部非负。用相位公式即得
$$
               \Re[e^{-\mathrm i\phi}\nu_y(z_g)]\ge0 .
$$
负磁腿给相反的相位。故两者也同样满足条带界，得到 (1)。

对于任意 $\alpha>0$ 和可见单位向量 $e$，再改用
$$
            \exp\big(u(\alpha z_x+\alpha^{-1}\bar z_x
                                        \pm 2\mathrm i e\cdot V_x)\big).
$$
这是允许的方向，因为 $\Re u>0$ 时新增的两荷源实部乘积的四倍等于新增可见虚部的模方。实锥条件在加法下保持。用两个符号各作一次对数微分，得
$$
       2|\Im(e\cdot D_x)|\le
         \Re\big(e^{-\mathrm i\phi}\alpha R_x^+
                           +e^{\mathrm i\phi}\alpha^{-1} R_x^-\big) .
$$
固定实 $y_0$，令 $y=y_0+\mathrm i\epsilon$，$\epsilon>0$。把 $\cos\phi$ 趋到 $\epsilon/(2t)$，$\sin\phi$ 两种符号都取。除以 $\epsilon$ 再送 $\epsilon$ 至零，得到
$$
      4t|e\cdot D'_x|\le \alpha(R_x^++\sigma 2t(R_x^+)')
                   +\alpha^{-1}(R_x^--\sigma 2t(R_x^-)') .
$$
各括号非负由 (1) 也可见。对 $\alpha$ 取下确界，$e$ 取最佳方向，就得 (2) 的第一步。第二步可对两种 $\sigma$ 的乘积取几何平均，它不超过 $R_x^+R_x^-$。

## 两个反向源

最后对任意非负窗 $a,b$ 有
$$
           \nu_y(z_a)\nu_y(\bar z_b)
                         \le\nu_y(z_a\bar z_b)\qquad(y\in\mathbb R).
                                                                    \tag{4}
$$
证明时给开侧再放入 $\exp(p z_a+w^{-1}\bar z_b)$，固定的正负磁源 $t h$ 也先各给一枚变量，一个作正幂，一个作倒数。由[同点计数所用的齐次逼近](count.md#把计数保留在稳定式中)，乘掉单项式分母后是实稳定逼近。确实所有正荷源变量同时转 $-\mathrm i$，所有负荷源变量同时转 $\mathrm i$ 后均在右半平面。面上的正、负角变量对应开侧的相反荷源，按同一规则作代换。各项因配平而无相位。$A$ 的各个变量也按其方向作上述代换再提系数。

提取面角指数 $s$，其余变量特化为所需的正实数，留下 $p,w$。对 $p,w>0$ 的混合对数微分非正，由实稳定的 Rayleigh 不等式及极限得到。单项式分母不影响这个混合微分。换成 $p,w^{-1}$ 后符号倒转，送这两个源强到零就得到 (4)。于是 (2) 的最后两步及 (3) 都成立。

例如，给任意两枚非负窗 $a,b$，对 (3) 乘 $a_x b_w$ 求和再用 Cauchy，得
$$
     4t^2\left(\sum_x a_x |D'_x|\right)
              \left(\sum_w b_w |D'_w|\right)
                \le\sqrt{\nu_y(z_a\bar z_b)\nu_y(z_b\bar z_a)} .
$$
(2) 在右边有消失的磁均值时有更强的结论。若要比较原来的无辅助场读数，还须另外控制移去实场的代价。
