# 以同一正驻定律读两条实际链的势和后验变化

**研究推导，待复核。** 用[两时刻的输入、读取及次数](polar.md)和[共同有限表上的真实后验 (1)](versus.md)。本页 $p$ 始终同一份。单份与互距估计同时对预定有限目标成立，所有真实读数的身分均在各自本律中先确定。

## 代表可以在比较前固定

置
$$
       V_j^i=C_p\big((F_{q_j^i})^\natural-F^p\big),\qquad
                         c_j^i=J_c V_j^i .
$$
在内窗选定同一长度的前传，得到
$$
 \boxed{\begin{aligned}
    V_j^i&\equiv H_j^i,\quad pH_j^i=0,\quad
                 H_j^i=\mathcal O_1,\quad c_j^i=\mathcal O_1^0,\\
    \Delta H_j&=U_c\Delta c_j+\mathcal D_1(\delta).
 \end{aligned}}                                                     \tag{1}
$$
第二行不对 $F_{q^1}$、$F_{q^2}$ 本身预设互距连续性。

先沿[联合表比较 (1)](entrance.md#先在联合表上比较)计算。因 $\natural$ 只删掉驻定律大于另一侧两倍的部分，各单律等式在 $p$ 上可以任意指定 $d^A$ 精度共读。联合更新投给粗表后为
$$
         V_{j+1}^i=\mathcal P V_j^i+N_j^i+X_j^i,\qquad
             N_j^i\equiv0,\quad X_j^i=\mathcal O_1,\qquad
                       \Delta X_j=\mathcal D_1(\delta),
$$
各项已居中。确实 $X_j^i$ 除任意幂余量外只需读新增各档前后的条件对数差，在半宽 $C L^2$ 上取[局部真实对数](polar.md#势只用一侧的保护)，再用指数层尾。两份 $N_j^i$ 仍按原文各自有共同高矩指数层尾，无需它们之差较小。$J_c V_j^i$ 和[原读取](entrance.md#一份同余代表)的 $J_c V_j^i$ 只差 $O(d^{\rho-\epsilon})$，因为新增读取各自的好集保护，在 $p$ 下改变的概率至多是 $d^{\rho-\epsilon}$ 乘半宽多项式，用高矩和 $J$ 的弱矩界。因此各自有一次上盖。

在两份式子中都取 $H_j^i=V_j^i-\sum_{h<l}\mathcal P^h N_{j-h-1}^i$，$h$ 从零起。由[两向谱尾](tempered.md#两个方向的谱尾)，低于三次簇的非真空投影对 $\Delta X_j$ 从未来反推，高带同样从过去传到当前。取 $l=\lceil C_0 L\rceil$ 使两端误差均可小于 $d^A$，即得 (1)，前常数和 $H$ 的空间尾仍可用 $d^{-C}$ 乘指数。每次需要更高精度时可先统一 $l$。因后面仅按同余及 $c_j^i$ 计算，增大 $l$ 所换的只是一份普通平移差。

## 两向一步

固定 $K\ge\rho$ 的整数。设已知 $\Delta c_j=\mathcal D_1^0(e)$，其中 $\delta\le e\le d$，则由 (1) 有 $\Delta H_j=\mathcal D_1(e)$。可取
$$
 \begin{aligned}
      H_{j+1}^i&\equiv[\mathcal T(H_j^i)]_{\le K}+E_j^i,\\
      \widehat q_j^i&=\widehat q_{j+1}^i[\mathscr L(H_j^i)]_{\le K}
                                                        +S_j^i ,
 \end{aligned}                                                       \tag{2}
$$
其中
$$
      E_j^i=\mathcal O_\infty,\quad S_j^i=\mathcal O_\infty^*,\qquad
        \Delta E_j=\mathcal D_\infty(e),\quad
                       \Delta S_j=\mathcal D_\infty^*(e).           \tag{3}
$$
上式中的 $\widehat q$ 用[连续截断](polar.md#截断概率的实际读取)。下面核对 (3) 两个互距项。

先在[后验展开 (3)](feedback.md#有限对数去掉边界)取相同两层方盒，$R=\lceil C_b(1+n+L^2)\rceil$。对半宽超过单侧比较范围的 $n$，下面所有带半宽多项式的估计可将幂次增大，因 $\delta\ge d^{m_0}$，各自的粗上盖已足够。其余情形在 $p$ 下有
$$
    l_i=\sum_{x\in\Omega}\tau_x\Pi_R^p H_j^i+B_i+E_i^\partial,
                    \qquad \|E_i^\partial\|_{u,p}
                           \le C(1+n)^C d^A ,
$$
任意预定 $A,u$。这是用 $\natural$ 的单侧保护将原[两份内部对数](../equator/columnpair.md#先还原整盒的对数)放入 $p$。先截断，各移入项均在本律有多项式高矩，失效只在 $p$ 质量任意幂处。然后才在 $p$ 上用 (1) 重排大原函数。故 $B_i$ 在 $p$ 下只读外部，$\Delta B$ 按相减为 $\mathcal D_1(e)$ 的无权矩估计，另付半宽多项式。

在各阶条件累积量中照[去掉边界](feedback.md#有限对数去掉边界)逐项撤去 $B_i,E_i^\partial$。每份删去项的误差已有任意指定 $d^A$ 精度，不需对它所用的大原函数求差。有限后验余项的差按[共同坏集 (1)](versus.md)支付。在给定档的对数上用这个式子，代入联合更新，再用[同余重排](tempered.md#多线性乘积的预算)，即得势式的 (3)。作粗表预测时可在 $s$ 与 $\rho$ 之间留固定余量。对模一细柱 $f$，若 $Y_i$ 表给半宽 $8R$ 的粗表后的实际有限预测，则
$$
   Z_i=Y_i-[\mathscr L(H_j^i)]_{\le K} f
       =(1+n)^C\mathcal O_\infty,\qquad
              \Delta Z=(1+n)^C\mathcal D_\infty(e).
                                                                    \tag{4}
$$
$Y_i$ 及截断的有限条件矩只多付 $(1+R)$ 的固定层权，全部无限尾由完整带和带 $d^{-C}$ 的指数层尾支付。

## 后验测试的最后一次转换

$Y_i$ 是同一张有限粗表上的函数，且 $q_j^i f=q_{j+1}^i Y_i$ 准确。写 $q_+=q_{j+1}$，有
$$
      S_j^i f=(\widehat q_j^i-q_j^i)f+
           (q_+^i-\widehat q_+^i)Y_i+\widehat q_+^i Z_i .
$$
第一项的差用[局部读取 (3)](polar.md#截断概率的实际读取)。第二项先固定 $Y_1$ 只换测度，同样使用该式。对 $Y_1-Y_2$ 则用该页 (4) 取 $s=\rho$，再用该页 (5) 估预测差。两项合计至多 $C(1+n)^C\delta d^{\rho-1-\epsilon}$。第三项之差用 (4)，其中 $\widehat q_+^2 \Delta Z$ 可取 $s$ 任意接近一，而 $(\Delta\widehat q_+)Z_1$ 用 $\mathcal D_1^*(\delta)$ 及 $\mathcal O_\infty$。故
$$
           |(\Delta S_j)f|\le C(1+n)^C e\,d^{\rho-1-\epsilon}
                            \qquad (\|f\|_\infty\le1).
$$
单份上盖为 $C(1+n)^C d^{\rho-\epsilon}$。对一般固定 $u_0>\rho'$ 的测试，直接从 (2) 的定义式作差，沿用 $\Delta H=\mathcal D_1(e)$、$\Delta\widehat q=\mathcal D_1^*(\delta)$ 及[矩预算](tempered.md#多线性乘积的预算)，得
$$
                |(\Delta S_j)f|\le C e\,d^{-\epsilon}|f|_{u_0,M}.
$$
在每个有限表上插值，对目标 $u>\rho'$，令 $u_0$ 从上方趋近 $\rho'$，所得 $d$ 的幂趋近
$$
                   (\rho-1)(1-\rho'/u)=\rho(1-1/u)-1 .
$$
按层求和给 (3) 最后一式。单份的插值仍用[原来的反向一步](feedback.md#还原两向更新)。这一步是在所有对偶误差合并以后才作降矩。
