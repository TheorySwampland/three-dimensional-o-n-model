# 有限平方接触下的镜面线性泛函

**条件定理，研究推导待复核。** 用[镜面 Fourier 对角](trace.md)的 $\beta_\chi$ 自由态、磁高斯列及半图记号。只将实际定标二点局部强平方收敛放宽为每个固定大盒上的平方积分有界，即[小圈与交叠 (1)](light.md)。仍取左侧距面有正间隙的固定有界开盒 $D$，其内测试默认连续紧支。记
$$
   Z=X+\mathrm iY,\quad V=XX'+YY',\quad
        \widehat V=V+\sigma W ,
$$
$W$ 是独立于两份场的实白噪声。沿所取子列，若单色格胞核平方的接触质量为 $b$，则 $\sigma^2=2b$。该接触质量总可再取子列得到。极限单色核 $c$ 仍局部平方可积。

用 $\mathcal H=L^2(Z|_D)$ 的复线性泛函，按弱拓扑取闭单位球。只看镜面总荷为零的 Fourier 指标 $q$。有以下结论。

* 沿任一子列，可以再取子列、非负数 $m_R(q)$ 及单位球中的 $\ell_{R,q}$，使
  $$
        \sum_q m_R(q)\delta_{\ell_{R,q}}\Longrightarrow\nu
  $$
  为有限正测度的弱收敛。对任一 $P\in\mathcal H$ 和[表示它的原格读数](trace.md#半图的映射)，
  $$
               \sum_q\left|T_R(P_R)(q)-\sqrt{m_R(q)}
                                             \ell_{R,q}(P)\right|^2\to0 .       \tag{1}
  $$
* $\nu$ 几乎处处的 $\ell$ 只读总荷零部分，$\ell(1)\ge0$，并有
  $\ell(P(-\theta))=\overline{\ell(P(\theta))}$ 对实读数成立，其中高斯场上的 $-\theta$ 指 $Z\mapsto\bar Z$。
* 对 $\nu$ 几乎处处的 $\ell$，同时对所有非负、平方可积的 $\widehat V$ 可测函数 $B$，
  $$
           \boxed{\qquad
                      (\ell\otimes\ell)\big(E_W B(\widehat V)\big)\ge0 .
                   \qquad}                                         \tag{2}
  $$
  $E_W$ 只积白噪声。这里两枚泛函的指标相同，未取共轭。

## 正单项的全部迹

先取 $B(V_R)=\prod_{j=1}^k V_R(h_j)$，$h_j$ 均非负。写 $B(V_R)=\sum_i F_i\otimes F_i$，$F_i$ 实，按点和实色展开即可。用半图映射构造正算子
$$
                 A_R=\sum_i |T_R(F_i)\rangle\langle T_R(F_i)|
$$
先保留**全部**镜面指标。因实读数满足 $T_R(F_i)(-q)=\overline{T_R(F_i)(q)}$，$K_R(B(V_R))(q)$ 是此矩阵的 $(q,-q)$ 项。令 $\mathcal B=E_W B(\widehat V)$，以实高斯空间的核理解，再复化。它是 Hilbert–Schmidt 正算子。事实上先对 $V$ 作[正的空间投影](trace.md#在空间上先作正投影)，白噪声配对给各非负测试的非负内积，逐项都是正核，取二阶极限即可。

用[极限反射映射](trace.md#固定磁窗的迹估计) $T$，置 $A=T\mathcal B T^*$。则
$$
 \begin{aligned}
     \langle T_R(P_R), A_R T_R(Q_R)\rangle
                        &\longrightarrow\langle TP, A TQ\rangle ,\\
                       \operatorname{tr} A_R &\longrightarrow \operatorname{tr} A .
 \end{aligned}                                                     \tag{3}
$$
首行只需固定磁多项式。它在两份独立全图上用 $V_R$，并在两份各自的反射侧读相应多项式。按[重叠矩](../recurrent/bubble.md#没有外腿的重叠矩)正好得到第一行。说明多项式外腿不改变该论证。每枚重叠位置有两腿，普通位置只有一腿。两份 Wick 上界合并后为圈及路径，路径两端都是普通宽窗。路径上近对和不同连通分量间近对的贡献都趋零，因行和有界，单边局部一阶质量随半径趋零。圈上只有二圈可以留接触。在每层用[跨组配对](../../os/cluster.md)将二圈处的近对同时提取，误差中的近对不再是二圈。其余分离位置的联合矩用磁高斯收敛及分离解析图。每个二圈的接触只在同色出现，合计给 $\sigma^2$。这一步不需要先除以四阶亏损。

第二行的下界由第一行及有限维压缩得到。上界用
$$
                   \operatorname{tr}A_R
                        = E_{\rm full} B(V_R(\theta,\theta\circ\vartheta)).
$$
这是[正投影的镜合](trace.md#在空间上先作正投影)。所有 $h_j\ge0$，由实色配对上界可将右边放大为同协方差高斯的 Wick 和。此时每枚标号在本侧和另一侧各有一腿。跨面边均在固定间隙外，定标后一致有界且收敛。删去这些边，余下同侧边的图仍是路径和偶圈的并。与首行相同，只有同侧边组成的二圈的接触保留，每次为 $\sigma^2$。因此上界极限为
$$
                   E B\big(X(X\circ\vartheta)+Y(Y\circ\vartheta)+\sigma W\big)
                               =\operatorname{tr} A .
$$
最后一个等号先用有限胞空间投影，按 (1) 所引的反射接合即为相应迹。撤去空间投影时左边用极限核平方可积、跨面核光滑及高斯配对，右边用 $T$ 为 Hilbert–Schmidt 及核的二阶收敛。这就证明 (3)。

于是 $A_R$ 可在迹范数中用两侧固定磁多项式的有限矩阵逼近。具体取有限个 $TP$ 线性无关，在其张成空间上压缩，使 $A$ 的迹尾任意小。这可由 $A=T\mathcal B T^*$ 及多项式稠密得到。在相应的原格向量上压缩，由 (3) 及 Gram 收敛，迹尾同样小。对正算子 $B$ 和正交投影 $P$，
$$
            \|B-PBP\|_1\le 2\sqrt{(\operatorname{tr} B)
                                           \operatorname{tr}((1-P)B)} ,
$$
用两次 Hilbert–Schmidt 不等式即可。这里下标一表迹范数。等价地，对任何有限实张量和 $\mathcal B_j$ 以二阶均值逼近 $\mathcal B$，以磁多项式作两侧的腿，则
$$
                \lim_{j\to\infty}\limsup_R
            \| A_R-T_R \mathcal B_j T_R^*\|_1=0 .                    \tag{4}
$$
这里 $T_R \mathcal B_j T_R^*$ 指逐腿用原格对应的磁多项式。为见此，先用刚取的压缩矩阵代替 $A_R$。在固定有限组腿上由 Gram 收敛计算差的迹范数，再用
$\|T(\mathcal B_j-\mathcal B)T^*\|_1\le \|T\|_{\rm HS}^2\|\mathcal B_j-\mathcal B\|_2$，最后去掉压缩。线性组合后 (4) 也适用于任一固定多项式 $B$。

## 读出随机泛函

取 $\mathcal H$ 的实值磁多项式标准正交基 $P_i$，首项为一。按整体旋转及共轭分解选基，使每项变换时至多留在同一有限角组，选定的截断均取完整角组。可由可数稠密磁窗的 Hermite 积作出。以 $P_{i,R}$ 表其原格版本。选 $N_R\to\infty$ 足够慢，以保证
$$
        \sum_{i\le N_R}\|T_R(P_{i,R})\|^2\longrightarrow\|T\|_{\rm HS}^2 .
$$
这由逐有限组收敛取得。也可将任何固定可数测试表中的磁单项式预先依次加入正交化，取同一列。

只对总荷零的 $q$，置
$$
         m_R(q)=\sum_{i\le N_R}|T_R(P_{i,R})(q)|^2,\qquad
         \ell_{R,q}(P_i)=
             \frac{\mathbf1_{i\le N_R} T_R(P_{i,R})(q)}{\sqrt{m_R(q)}} .
$$
分母零时泛函取零。闭单位球可度量紧，取加权测度的弱收敛子列。对基的有限和 (1) 直接成立。一般读数用有限和逼近，原格 Fourier 二阶误差由反射控制，随机泛函一侧用单位范数和总质量界。极限的反号、总荷及常数项性质由逐基传递。

现在取 $B$ 为任一实多项式的平方，$K_R(B(V_R))(q)\ge0$。用 (4) 在 $(q,-q)$ 上求误差绝对和，不超过矩阵迹范数。有限张量和在这些位置由 (1) 给出相应的 $m_R(q)(\ell_{R,q}\otimes\ell_{R,q})(\mathcal B_j)$，误差绝对和趋零，因两侧各有二阶界。张量泛函范数不超过一，去掉 $j$ 后得到
$$
       \sum_{q\ {\rm 中性}}
             \left|K_R(B(V_R))(q)-
                 m_R(q)(\ell_{R,q}\otimes\ell_{R,q})(\mathcal B)\right|\to0 .
$$
固定二阶张量上的 $\ell\mapsto(\ell\otimes\ell)(\mathcal B)$ 在弱闭单位球上连续，先用有限张量和即可。故在极限测度下几乎处处非负。最后用可数测试和有理系数取同一零集，由于有限个 $\widehat V$ 读数有小指数矩，按[平方逼近](trace.md#非负函数的移入)可在二阶下逼近任意非负可测读数，$E_W$ 仍是压缩，得到 (2)。
