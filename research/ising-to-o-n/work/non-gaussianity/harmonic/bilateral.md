# 两份三比一亏损给出的相对根谱

**研究推导，待复核。** 对[反向谱隙的分层估计](resonance.md)给出较强的输入形式。保留该文的正角曲率及反向角谱隙。在正源端改用一枚反号腿的二阶差分。这样不用输入任一窗的自配亏损。

## 结论

零场铁磁有限球面图，$N\ge2$，允许确定的不同半径。对非负窗 $f,w$ 置 $L=G(f,w)>0$，沿用[两窗记号](aperture.md#结论)。定义
$$
      m=M/L^2,\qquad P_*=\frac{R_f R_w}{L^4}
                  =\frac{d_{w|f}d_{f|w}}{L^2}.
$$
其中 $R_f=B(f,f;f,w)$，$R_w=B(f,w;w,w)$。取 $\Psi(x)=Z(x f/L,w)$ 的全部根模倒数 $\gamma_i$，按重数，$\omega=\max\gamma_i$，空表取零。则对 $0<b\le1$，
$$
 \boxed{\qquad
       \sum_{b\le\gamma_i\le2b}\gamma_i^2
             \le C b^{-2}\sqrt{P_*},\qquad
        m\le C P_*^{1/6},\qquad
        \omega\le C P_*^{1/8}.
       \qquad}                                                      \tag{1}
$$
因 $R_f^2\le D_f M$，有 $P_*\le\sqrt m\,E$，故这也给出[用单窗亏损的版本 (1)–(2)](resonance.md#结论)。两单腿若都已知，(1) 可直接保留它们的实际值。$N\le4$ 时还有[两块振幅的强界](../frame/product.md#先换配对方向再作两次-cauchy)。

## 反号腿的差分

先取 $L=1$。用 $F=\log Z$，$p,q$ 表两组荷源。对非负 $h$ 有
$$
         0\le U(h)=G(f,h)-F_{q_f}(h,w)
                              \le B(h,h;f,w).                      \tag{2}
$$
事实上 $x\mapsto F_{q_f}(x h,w)$ 在[稳定多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)上是实有理上半平面自映射或实常数，极点均为负数。因而它在非负轴上二次导数非正且不减，见[正源乘积分解](../axispair/angle.md#正源上的乘积分解)中同一个一元表示。用总荷配平，零处值为零，一次导数为 $G(f,h)$，二次导数为 $-2B(h,h;f,w)$。积分即得 (2)。第二对 $f,w$ 固定非负，第一对半正定，所以对 $u\ge0$，
$$
        U(w+u f)\le(\sqrt{R_w}+u\sqrt{R_f})^2 .                    \tag{3}
$$

用[两源行列式 (5)](aperture.md#在两个正实点读出矩阵代价)表示
$P(u,v)= Z(w+u f,w+v f)/Z(w,w)$，写 $b_i,e_i$ 为其中矩阵 $B$ 的特征值及单位正交特征向量。对每个逼近有
$$
     \partial_v\log P(u,0)=\operatorname{tr} C+
                 \sum_i \frac{u}{1+u b_i}\,\|A^\top e_i\|^2 .
$$
故取 $t=1/b$，有
$$
 \begin{aligned}
    \sum_i\frac{2t^2 b_i\|A^\top e_i\|^2}
                      {(1+t b_i)(1+2t b_i)}
     &=U(w)+U(w+2t f)-2U(w+t f)+o(1)\\
     &\le C(R_w+t^2 R_f)+o(1).
 \end{aligned}                                                       \tag{4}
$$
$o(1)$ 只取多项式逼近极限。$G(f,w+uf)$ 作为仿射项正好消掉。无需估计可能很大的 $V_f$。

## 逐根计入同一份差分

由[反向角谱隙 (4)–(5)](resonance.md#给每一根交叉行的预算)，$b/2\le b_i\le3b$ 时
$$
          \|A^\top e_i\|^2\gtrsim b^4 .
$$
因为在 $t_i=1/b_i$，该处 $Y_{t_i}^\top e_i$ 的模至少为 $c/(1+t_i)$，也至多为 $t_i\|A^\top e_i\|$。每个这样的 $i$ 对 (4) 左端至少贡献 $c b^3$。因此
$$
           b^2\#\{i:b/2\le b_i\le3b\}
                         \lesssim b^{-1}R_w+b^{-3}R_f+o(1).
$$
[换回原根](resonance.md#从有背景的一侧根换回原根)只需另花 $C b R_w$。最后，将 $f,w$ 再乘互为倒数的正数，使
$$
                    R_f=b\sqrt{P_*},\qquad
                    R_w=b^{-1}\sqrt{P_*}.
$$
这样不改 $\Psi,m$，所以得到 (1) 首式。若某个 $R$ 为零，由[斜率界](../frame/slope.md#结论)及交换两端有 $m=0$。当 $m>0$ 时对 $b\ge m/2$ 的二进带求和，$m\lesssim m^{-2}\sqrt{P_*}$。最大根取 $b=\omega$，得 $\omega^4\lesssim\sqrt{P_*}$。这证明 (1) 的余项。

## 只用一份同号表的推论

固定 $L=1$ 和一个未重新平衡的单位，(4) 还给
$$
       \sum_i\frac{b_i^5}{(1+t b_i)(1+2t b_i)}
                       \lesssim R_f+t^{-2}R_w,\qquad t>0.          \tag{5}
$$
这里 $b_i$ 改为真实函数 $P(\cdot,0)$ 的根模倒数。先只保留任意有限批非零倒根，在 (4) 中用 (5) 前的逐根下界，随后取逼近极限并放开所选有限批。该推论直接在有背景的根上计算，允许倒根集中在许多量级。
