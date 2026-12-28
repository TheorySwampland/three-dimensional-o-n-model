# 整段长弧上的单个非磁底能可以只按磁净位移展开

**原格研究推导，待复核。** C203 在 [C201](span.md#结论) 的长弧上，$\kappa>0$ 可统一减小，$\mathscr R=a^{1-\kappa}$。记 $Z_j=Z_{t_j}^0$，$D=D_*(t)$，$h=h(Z_t^0)$ 为 [C183](detector.md#结论) 的活动，$\mathcal T=\mathcal T(Z_t^0)$。固定 $B$，所有式子在 $I_i(B)$ 内成立，使用固定步及对数余量时先取稍大固定 $B$。时间积分记为
$$
             X^0(t)=\int_{t_i}^t V_{\rm m},\qquad
        \lambda_O(t)=\langle e_O,D e_O\rangle+
                             \mathcal T(h,e_O,e_O)
                     +\mathcal A_2(Z_t^0)(e_O,V,e_O).
$$
$e_O$ 是每一条非磁三次正底轨道的正单位和，$\mathcal A_2$ 取[实际 Codazzi 式 (2)](../extended/codazzi.md#结论)的中槽。以 $\beta_{O,i}(u)=\mathcal T_i(u,e_O,e_O)$ 表磁线性行。

## 结论

对 $\lambda_{O,i}=\lambda_O(t_i)$ 有
$$
 \boxed{\quad
       \lambda_O(t)
          =\lambda_{O,i}-\beta_{O,i}(X^0(t))
               +O_B\big(\mathscr R^2+|\lambda_{O,i}|\mathscr R\big)
               \quad}                                               \tag{1}
$$
允许 $|\lambda_{O,i}|\gg a$。取
$$
           \mathcal O=\{O:|\lambda_{O,i}|\le a^\kappa\},\qquad
                     H=\operatorname{span}(e_O:O\in\mathcal O).
$$
对每个报告时刻，若为第二种内点且 $a_j\ge a^{1+\kappa/4}$，取 $Y_j=P_H\widehat e_j$，$\widehat e$ 按 [C198](relative.md#结论)；其余取 $Y_j=0$。则
$$
 \boxed{\begin{aligned}
        |Y_j-h_j|&\le C a^{1+\kappa/4},\qquad |Y_j|\le C a,\\
    \big(\lambda_{O,i}-\beta_{O,i}(X^0(t_j))\big)Y_{j,O}
            &=\tfrac12\mathcal T_i(Y_j,Y_j,e_O)
                              +O_B(a^{2+\kappa/2})\quad(O\in\mathcal O).
 \end{aligned}}                                                      \tag{2}
$$
$h_j=h(Z_j)$。特别每个在所选段内曾达固定正倍 $a$ 的正底分量都属于 $H$。若某个 $O$ 在 $i,j$ 两处都达到这个门槛，则 $\beta_{O,i}(X^0(t_j))=O(a)$，在 $\mathscr R$ 单位是一个严格小幂。

## 把导数里的一份矩阵移回端点

沿整弧 $h=O(a)$。确实第二种由 [C199](every.md#结论)，其余由 [C202 (1)–(2)](envelope.md#在实际长弧上的读法)。相邻步内用导数上盖和 C201。每条 $O$ 在 $S$ 中只有一维，故
$$
                  |D e_O|\le C\big(|\lambda_O|+a\big)
$$
由交叉块上盖。用 $h'=V_{\rm x}+O(a w)+\mathrm{tail}$，微分 $\lambda_O$ 前两项，$\mathcal T(V_{\rm x},e_O,e_O)$ 准确消去。导数在 $\mathcal T$ 上只付 $O(a w)$。Codazzi 的两个外槽只付 $O((|\lambda_O|+a)w)$。中槽的 $\mathcal A_2(e_O,D V,e_O)$ 由最后一项取 $V'=-DV+O(w^2)$ 消去。得
$$
            \lambda_O'=-\mathcal T(V_{\rm m},e_O,e_O)
                                    +O((|\lambda_O|+a)w)+\mathrm{tail}.
$$
积分时 $\int w\lesssim_B\mathscr R$，各项尾之和是任意预定高幂，$|\lambda_O-\lambda_{O,i}|+\|\mathcal T-\mathcal T_i\|\lesssim_B\mathscr R$。代入即得 (1)。也可将误差中的 $|\lambda_{O,i}|$ 改为 $|\lambda_O(t)|$。

## 在每个有足够活动的位置

以下 $j$ 是 (2) 定义中未置零的位置。$w=o(a_j^2)$ 在其前后任意固定倍对数窗口内一致成立，因为 $r_j=a_j^{1/\gamma+o(1)}$，$a_j^2\ge a^{2+\kappa/2}$，且 $O(\log(1/a))$ 个所用步均在稍大弧内。$|e_l|\asymp a_j$ 在此用 [C137 (6)](hull.md#两种峰)。故可用 [C194](orbit.md#结论)、C198。特别
$$
  \begin{aligned}
      |D_j\widehat e_j|&\le C a_j^2,\qquad
         |P_{\rm hi}\widehat e_j|\le C a_j^2,\qquad
        |\widehat e_j-h_j|\le C_\epsilon a_j^{2-\epsilon},\\
       P_{\rm x} D_j\widehat e_j
          &=-\tfrac12 P_{\rm x}\mathcal T_j(\widehat e_j,\widehat e_j)
                                             +O(a^{2+\kappa}).
  \end{aligned}                                                       \tag{3}
$$
$\kappa$ 已取小于 C198 的固定指数。全矩阵上盖的磁输出用 $O(a_j)$ 交叉块。由此及 $|\lambda_{O,j}-(D_j)_{OO}|=O(a_j)$，
$$
                  |\lambda_{O,j}\widehat e_{j,O}|\le C a_j^2 .
                                                                    \tag{4}
$$
若 $O$ 不在 $\mathcal O$，(1) 给 $|\lambda_{O,j}|\gtrsim a^\kappa$。故该方向的标签只付 $O(a^{2-\kappa})$，删去时对 $\mathcal O$ 的输出只经交叉块，费用 $O(a^{3-\kappa})$。激发方向同理。未置零处因而有 $|Y_j-h_j|\le C a^{2-\kappa}$，取 $\epsilon<\kappa$。置零处由 C199、C202 即得 (2) 首行。

在 $O\in\mathcal O$ 上，置 $Y'=Y_j-Y_{j,O}e_O$。由 [C194 (1)](orbit.md#结论) 有
$$
   \langle e_O,D_j Y'\rangle
       =-\mathcal T_j(h_j,Y',e_O)+O(a^{2+\kappa}).
$$
核实误差。$|D_j e_O|\le C a^\kappa$，$|D_j Y_j|\le C a^2$，后式在删去快标签时用 (4) 控制每个被删项的对角，其余用交叉块。故 $|D_jY'|\le C a^{1+\kappa}$。$|D_j h_j|\le C a^{2-\epsilon}$。代入原式 $\mathcal A$ 的三个槽后均只付所写余量。近二次的矩阵误差还乘一份 $a$。若 $\kappa$ 需要减小，可先取其小于 $1/5$。在 (3) 里用这份交叉块，按 $\lambda_{O,j}$ 的定义即得
$$
                \lambda_{O,j}Y_{j,O}
                      =\tfrac12\mathcal T_j(Y_j,Y_j,e_O)+O(a^{2+\kappa}) .
$$
对 $\mathcal T_j$ 冻结，费用 $O_B(\mathscr R a^2)$。在 $\lambda$ 的 (1) 误差中改用 $|\lambda_{O,j}|$，由 (4) 另付 $O_B(\mathscr R a^2+\mathscr R^2 a)$。这就证明 (2)，置零处该式恒成立。最后的两点结论由 (4) 及 (1) 直接得出。
