# 两个中介三荷相隔时的主项

**研究推导，待复核。** 取[同壳三荷中介](triple.md)的三维临界自由 XY 及非零磁场全格距收敛。记 $q=2\Delta,\ D_2=q+\alpha,\ d=D_2+\Delta,\ D_3=d+\alpha$，以及
$$
               g_s=s^{-q},\quad B_s=s^{-D_2},\quad d_s=s^{-\alpha},
             \qquad G=g_R,\quad B=B_R,\quad M=R^{-2D_3}.
$$
仍用 $P=2x+i,Q=2y+j,T=2z+a,U=2w+b$，$x=0,y=R e_1$。现在 $p=|i|\ll s\ll t\ll R,\ h=|j-y|\ll R$。$z,a$ 各在 $s e_3,2s e_3$ 的小固定倍 $s$ 邻域，$w,b$ 各在 $t e_3,2t e_3$ 的小固定倍 $t$ 邻域。

## 结论

设 $\rho=g_t/g_s$。有
$$
 \boxed{\quad
 |C(P+Q-T-U)-C(P-T)C(Q-U)|
       \lesssim \rho\,(ph)^\alpha M B_s^3/d_t .
 \quad}                                                            \tag{1}
$$
两个主项各自的上界为 $C p^\alpha B_s^3$、$C h^\alpha M/d_t$。以下证明不需要三荷常数下界。对中介的一个固定形状紧集，若改取反射、共同旋转，或外点 $y$ 沿与上述两方向分开的射线，相应固定镜距内的估计仍成立。

## 两枚和一枚

同[双标签反向 (6)](triple.md#先交换两枚再交换一枚)，记
$$
 L(k,l)=C(P+y-z-w-k-l),\quad
 R(k,l)=C(x+Q-z-w-k-l).
$$
从 $x,i$ 反向所得项中取两伙伴 $z,a$ 为主项。以 $\mathcal S$ 表全部其余项 $L(k,l) R(k',l')$ 之和，$\{k',l'\}$ 是 $\{k,l\}$ 在 $\{z,w,a,b\}$ 中的补集。则
$$
 |C(P+Q-T-U) C(x+y-z-w)-L(z,a) R(w,b)|\le\mathcal S .              \tag{2}
$$
正向得到一个方向。在 $L(z,a),R(w,b)$ 中差向为 $x+i+w+b-y-j-z-a$，反向从 $z,a$ 倒读。若它们都到 $x,i$，对应的项就是前一乘积。若恰好一枚到 $w,b$，把这一条连接两个中介位置的迹反向，得到 $\mathcal S$ 中一项。若两枚均到 $w,b$，把这两条一起反向，得到 $L(w,b)R(z,a)$。各情形保留两中介间的编号连接，固定交换集合后可逆。这里与[双副本方向数](../../switch/identity.md#四个外腿)同样使用未指定配对的有向流。

## 主项的两次三角

普通 Wick 及反取一对的 Ginibre 给
$$
                   C(x+y-z-w)=G(x,z)G(y,w)(1+O(\rho)).
$$
乘 $C(2x-2z)$ 于 $L(z,a)$ 后从差向 $i$ 读，得
$$
 \begin{aligned}
 |L(z,a) C(2x-2z)-C(P-T) C(2x+y-2z-w)|
        &\le C(P-2z-w) C(2x+y-2z-a),\\
 C(2x+y-2z-w)&=C(2x-2z)G(y,w)+O(\rho B_s^2G).
 \end{aligned}
$$
第二行对 $x-z$ 用[六点交换](../pole/interval.md#四个窄团的相对误差)。其普通主项按上一行普通四点处理，额外两份三点为 $O(B_s g_t)$ 和 $O(B_s G)$。第一行的两因子分别至多为 $C g_t B_s^2 d_s p^\alpha$ 和 $C G B_s^2$，用[只放一枚远端 (3)](triple.md#只放一枚远端)。因此
$$
            L(z,a)=C(P-T)G(y,w)+O(\rho G p^\alpha B_s^3).
$$
同样乘 $C(2y-2w)$ 于 $R(w,b)$，有
$$
 \begin{aligned}
 |R(w,b) C(2y-2w)-C(Q-U) C(2y+x-2w-z)|
       &\le C(Q-2w-z) C(2y+x-2w-b),\\
 C(2y+x-2w-z)&= C(2y-2w)G(x,z)+O(B^2 g_t) .
 \end{aligned}
$$
第二行对 $y-w$ 用六点交换。第一行右边分别由[反射三荷 (2)](triple.md#三枚同号标签)及[单个普通端 (5)](triple.md#只放一枚远端)至多为 $C M h^\alpha/d_t$ 和 $C B^2 g_t$。所以
$$
            R(w,b)=C(Q-U)G(x,z)+O(g_t M h^\alpha/d_t).
$$

## 余项中保留每个编号的宽度

记近编号 $n\in\{z,a\}$、远编号 $f\in\{w,b\}$，
$$
                 e_z=e_w=1,\quad e_a=s^\alpha,\quad e_b=t^\alpha .
$$
置 $N_k=z+w+k$，并用
$$
 X_k=C(P-N_k),\quad X'_k=C(2x+y-N_k),\qquad
 Y_k=C(Q-N_k),\quad Y'_k=C(2y+x-N_k) .
$$
各项除以 $e_k$ 后分别有下列上界（乘固定常数）。
$$
\begin{array}{c|cc}
 &n& f\\ \hline
 X_k/e_k  & p^\alpha g_t B_s^2 d_s & p^\alpha B_t^2 B_s\\
 X'_k/e_k & G B_s^2                & G B_s B_t\\
 Y_k/e_k  & M h^\alpha/d_t         & M h^\alpha/d_t\\
 Y'_k/e_k & B^2 B_s/d_t            & B^2 g_s
\end{array}                                                        \tag{3}
$$
逐项说明。

* $X_n$ 用[单个远端的望远镜](triple.md#只放一枚远端)，近处两负腿为 $z,n$。若 $n=a$，首步把原来的 $H(x,x)$ 换成 $C(2x-z-a)\asymp B_s g_s$，首步其他三荷也按分开两腿的 (2) 多付一份 $s^\alpha$。若远点不沿第一轴，只须改变辅助射线。具体可在最后尺度直接对三近腿和三个远点作反射，辅助射线与远点夹角取锐角，起始两负腿和辅助射线与 $x$ 有共同镜面。中途若两辅助腿与远点的距离太小，则换成与远点有固定角度的射线。
* $X_f$ 乘 $G(x,w)$，在六点交换中用 $2x,w+f$ 为指定对。两项分别不超过
  $$
   C(B_t^2 e_f)(g_t B_s p^\alpha),\qquad
   C(B_s g_t)(B_t^2 e_f p^\alpha).
  $$
  用的是[普通近对](../pole/lattice.md#结论)及[两端近对](../pole/history.md#结论)。
* $X'_n$ 与主项中 $C(2x+y-2z-w)$ 同理，用指定对 $z+n$，另一因子始终是 $O(G)$。$X'_f$ 乘 $G(x,w)$，两项至多 $C(G B_t e_f)(B_s g_t)$ 和 $C(G g_s)(B_t^2 e_f)$，用 $d_t\le d_s$ 即得。
* $Y_k$ 用两组的反射三荷上界。$Y'_n$ 指定 $z+n,2y$，六点交换的两个乘积至多为 $C B^2 e_n G g_s$ 和 $C(G B_s e_n) B^2/d_t$。对 $Y'_f$ 改用 $w+f,2y$，得到 $C B^2 e_f G g_s$ 和 $C(G B_t e_f)B^2/d_t$。

回到 (2)，对 $L(k,l)$ 乘 $C(2x-z-w)\asymp B_s g_t$，对 $R(k,l)$ 乘 $C(2y-z-w)\asymp B^2/d_t$。前者用[近腿三角](../drift/cone.md#小锥和两端)，后者用[同号点裂](../pole/strong.md#结论)。按[单枚交换](triple.md#先交换两枚再交换一枚)，
$$
  L(k,l)\lesssim\frac{X_k X'_l+X_l X'_k}{B_s g_t},\qquad
  R(k,l)\lesssim\frac{Y_k Y'_l+Y_l Y'_k}{B^2/d_t}.
$$
置 $\xi=d_t/d_s$。分别除去 $e_k e_l$，再除去 $G p^\alpha B_s^3 d_s$ 和 $g_s M h^\alpha$，得到各类上界
$$
   \begin{array}{c|ccc}
             &nn&nf&ff\\ \hline
       L     &1&\rho\xi&\rho^2\xi^3\\
       R     &1/\xi&1/\xi&1
   \end{array}
$$
因为 $e_k e_l e_{k'}e_{l'}=1/(d_s d_t)$，每个非主项的费用至多
$C\rho G g_s p^\alpha B_s^3 M h^\alpha/d_t$。结合上述两次主项近似，除去 $C(x+y-z-w)$ 即得 (1)。
