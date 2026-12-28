# 一次壳差定出磁输出的全部异荷项

**原格研究推导，待复核。** C193 在 [C176](mask.md#同一个细层的参数) 的低速窗口。$b=\log B$ 是该处的实际标记步长。$D=D_*(t)$，$D_{\rm m}=P_{\rm m}D|_{S_{\rm m}}$，$T=T_3(t,b)$，$\mathcal T=\mathcal T(Z_t^0)$ 为[实际对称三点](../extended/codazzi.md#结论)。$e=e_i$ 是 [C134](matching.md#结论) 的纯非磁坐标，$|e|=a$。$w=o(a^2)$，$D e=O(a^2)$，$\|[P_{\rm m},D]\|=O(a)$。不选各荷内的单根。

## 结论

有有界的磁输出双线性式 $Q_t$，可用 $Z_t^0,D$ 的局部解析函数给出，沿实际轴 $\|Q_t'\|\le C w$，满足对任意固定的小 $\epsilon>0$
$$
 \boxed{\qquad
     P_{\rm m}D e
       =-P_{\rm m}\mathcal T(e,e)+D_{\rm m} Q_t(e,e)
                                     +O_\epsilon(a^{3-\epsilon}).
                  \qquad}                                          \tag{1}
$$
这比 [C168](normal.md#结论) 在此输入上多保留实际三点系数和所有不带活动幂的磁输出矩阵。小壳采用 [C177](interior.md#局部接触项) 的 $c$，先使 $2Bc$ 足够小以满足[实际远壁系数](../extended/outer.md#结论)。$B$ 已固定，$c$ 允许再小。

## 同层投影保留此前被去掉的一列

把 C177 (2) 的 $q$ 取为三，左乘末端准确行。写
$$
   R_s=\lambda_{3,s}\overline C_{3,s},\qquad
   J_s(v)=\lambda_{3,s}
                \big(\mathcal J_s((L_{Bc}-L_c)/3;v)\,W_3(s)\big).
$$
$\lambda_{3,s}$ 取在整份三次带，行列均按原真格对称。记 $T_s=T_3(s,b)$。按准确换算，
$$
          R_{s+b}T_s=T_s R_s+T_s J_s(x_s)-T_s^\perp+O_\diamond .
                                                                    \tag{2}
$$
$\perp$ 是逐荷补块，磁与非磁的两个交叉块都完整保留。用 [C180](frequency.md#有限矩阵) 的 $p(E)$ 对整式取样。固定步内冻结 $T_s,J_s$ 的系数，根据该页 (2) 之后的共同上盖及实际两端速度，代价 $O_\diamond$。$O_\diamond$ 取成 $O(a^{2-\epsilon})$ 即可。$p(E)x_s=e+O_\diamond$ 由 C179 (1) 及 C180 (3)。

有一份对输入线性的全纯矩阵 $R^u(Z)e$，使在 $s=t,t+b$ 两处有
$$
                  \big(p(E)R_s\big)^\perp
                               =\big(R^u(Z)e\big)^\perp+O_\diamond .
                                                                    \tag{3}
$$
确实按[实际定标确定余下矩阵](precision.md#实际归一确定余下矩阵)，
$p(E)\lambda_{3,s}(\overline C_{3,s}-C^u_{3,s})$ 的异荷部分是 $D_3^u(Z,e)^\perp+O_\diamond$。对剩下的 $p(E)\lambda_{3,s} C^u_{3,s}$ 用[交换子系数 (5)](../extended/codazzi.md#交换子的系数)的精确读数。该处 $\lambda_t R_3$ 只取向过去的高带链，此处 $C^u$ 是接触的相反数，故应取该链的相反数。两种读法均可只在对称层作。将此链的输入从 [C179 (1)](particular.md#一份可向两端延长的三次输入) 的 $u(s)$ 换成 $e$，真实表换成 $Z=Z_t^0$，误差 $O_\diamond$，按[完整插入的冻结](precision.md#第一行恰给一次插入中未定标的部分)和同一终端链收敛估计即可。最后 $p(1)=1$。两份全纯行相加给 $R^u$。在定标和投影处先用同一标记、同一外行和同一主截止，辅助高带不改变这些低行。

在 (2) 的取样式右乘 $e$，左乘 $P_{\rm m}$。$\|R_s\|\le C a^{1-\epsilon}$，$T e-e=O(a^2)$，$T$ 交叉块 $O(a)$，故所有需要的 $R_s$ 只读 (3)，且 $T_s^\perp e$ 的磁输出恰为 $P_{\rm m}T_s e$。以 $T_m=\exp(-bD_{\rm m})$，得到
$$
       P_{\rm m}T e=(T_m-1)\,P_{\rm m}(R^u(Z)e)e
                        +T_m P_{\rm m}J_t(e)e+O(a^{3-\epsilon}).
                                                                    \tag{4}
$$
$T_{\rm mm}-T_m=O(w+a^2)$ 可用[固定步传递](jacobian.md#真实一次报告传递)。在左侧将 $T_s$ 冻结的误差是 $O(w)|e|$，也可吸收。

## 输出端保留整份矩阵函数

令
$$
    j(z)=g_0(z)^{-1}\int_0^\infty
                         \frac{L_{Bc}(r)-L_c(r)}{3}r^{z-1}\,dr .
$$
这是零附近的全纯函数且 $j(0)=\log B=b$，因 $L_c(0)=3$ 且只取紧壳之差。由[三次点对 (1)](../extended/outer.md#结论)，
$$
                     P_{\rm m}J_t(e)e
                           = j(D_{\rm m})P_{\rm m}\mathcal T(e,e)
                                             +O(a^3).
$$
两个输入幂各用 $D e=O(a^2)$，余下从 $D$ 换成 $D_{\rm m}$ 时交叉块再付 $O(a)$。方向积分 $4\pi$ 已在 $\mathcal T$ 中。$T=e^{-bD}+O(w)$，置 $\psi_b(z)=(e^{-bz}-1)/z$，同理
$$
                 P_{\rm m}T e=\psi_b(D_{\rm m})P_{\rm m}D e+O(a^3)
$$
因为 $P_{\rm m}e=0$。$\psi_b(0)=-b$，故 (4) 给 (1)，其中可取
$$
        Q_t(u,u)=P_{\rm m}(R^u(Z)u)u+
         \left(\frac{1+e^{-bz}j(z)/\psi_b(z)}{z}\right)(D_{\rm m})
                                              P_{\rm m}\mathcal T(u,u).
$$
分式在零可去，由极化取双线性式。所有函数的导数在较小球上有界，$Z',D'$ 均为 $O(w)$，得到所述时间上盖。
