# 高斯化的对称收缩与相对矩阵界

**研究推导，待复核。** 设 $p,q$ 都是有限维标准正态与有界信号的卷积，记 $\gamma$ 为同维标准正态。维数任意，本页不依赖旋转对称性。用[正则输运](convex.md#正密度与导数界)获得将 $p$ 送到 $\gamma$ 的收缩，比较两个输入律时可以直接控制导数的相对误差。

## 凸梯度

存在唯一的凸梯度收缩 $S:\mathbb R^n\to\mathbb R^n$ 满足 $S_\# p=\gamma$。写 $A=DS$，则在几乎处处
$$
      0\prec A(y)\preceq I,\qquad
                        p(y)=\gamma(S(y))\det A(y).
                                                                    \tag{1}
$$
这里两份密度都相对 Lebesgue 测度。确实令[两份回归 (1)](convex.md#耦合与结论)的正则参数趋于无穷。第一份回归均为凸梯度一 Lipschitz 映射，且在给定 $Y$ 时 $Z$ 的条件方差之迹至多 $n/\lambda$。回归在原点也一致有界，因为在 $p$ 下平均为零。沿一条局部一致收敛子列，极限 $S$ 仍为凸梯度收缩，且确实将 $p$ 送到标准正态。唯一性见下面的比较。

给出 (1) 的局部论证。取 $S$ 的任一可微点 $y$。导数为对称半正定收缩，若奇异，则半径 $h$ 的闭球像体积为 $o(h^n)$，与正密度推前矛盾。记 $A=A(y)$，对固定 $0<\epsilon<1$，小 $h$ 时以
$$
        E_h=y+h A^{-1/2}\overline{\mathbb B},\qquad
        V_h=S(y)+h A^{1/2}\overline{\mathbb B}
$$
表示两个椭球，$\mathbb B$ 表欧氏单位球。有 $S(E_h)\subset V_{(1+\epsilon)h}$。并且若 $v\in V_{(1-\epsilon)h}$，则 $S^{-1}\{v\}\subset E_h$。因为在 $x\in\partial E_h$ 上 $(x-y)\cdot(S(x)-v)>0$，从 $y$ 经 $x$ 的外射线上由单调性仍严格正。故
$$
       \gamma(V_{(1-\epsilon)h})\le p(E_h)
                    \le \gamma(V_{(1+\epsilon)h}).
$$
令 $h,\epsilon$ 依次趋于零即得 (1)。Lipschitz 可微定理给出几乎处处的可微性。

## 与另一收缩比较

以 $R$ 表对 $q$ 的相同构造，$B=DR$，相应版本只须几乎处处定义。则
$$
  \boxed{\quad
   \frac12\mathbb E_p |R-S|^2+
      \mathbb E_p\left[
          \operatorname{Tr}(A^{-1}B)-n-\log\det(A^{-1}B)\right]
          \le D(p\Vert q).
          \quad}                                                    \tag{2}
$$
特别有
$$
  \boxed{\qquad
        \mathbb E_p\left[
              |R-S|^2+\|(B-A)A^{-1/2}\|_{\rm HS}^2\right]
                  \le 2 D(p\Vert q).
        \qquad}                                                     \tag{3}
$$
取 $q=p$ 给唯一性。取 $q=\gamma$ 给
$$
               \mathbb E_p\operatorname{Tr} A^{-1}
                       \le 2 D(p\Vert\gamma)+2n ,
$$
因为 $x-1-\log x\ge x/2-1$。若输入信号的平方模至多 $C n$，右边为 $O(n)$，由条件于信号后的高斯平移熵界。

具体地，对任一凸梯度收缩 $P$，
$$
        \int\gamma(P(y))\det DP(y)\,dy\le1 .
$$
先对 $P$ 卷积磨光，再加趋于零的正倍恒等映射，此时是全局微分同胚，积分等于一；按导数的几乎处处收敛及 Fatou 即得。因此
$$
    \mathcal V(P)=\mathbb E_p[
            \log p-\log \gamma(P)-\log\det DP]\ge0 .
$$
在 $P=S$ 处取零，在 $P=R$ 处取 $D(p\Vert q)$。沿 $(1-t)S+tR$ 作凸插值，右导数在 $t=0$ 非负。其值为
$$
     \mathbb E_p[S\cdot(R-S)+n-\operatorname{Tr}(A^{-1}B)] .
$$
这里可以直接取差商，由凸性从上单调趋于导数，而 $t=1$ 的差商绝对可积。故积分也从上取限，由非负性知所得右导数有限。将两端差减去起点右导数即得 (2)。

对 (3) 令 $U=A^{-1/2}BA^{-1/2}$，取正交本征基。因 $A\preceq I$ 及 $U^{1/2} A U^{1/2}\preceq I$，在 $U$ 的本征值 $x$ 所对应的单位方向，$A$ 的对角元至多 $\min(1,1/x)$。于是
$$
      \|(B-A)A^{-1/2}\|_{\rm HS}^2
          =\operatorname{Tr} A(U-I)^2
          \le 2\operatorname{Tr}(U-I-\log U)
$$
由 $(x-1)^2\min(1,1/x)\le2(x-1-\log x)$。这证明 (3)。

当信号律随参数可测且有公共有界支撑时，可测性也可由唯一性得到。信号律在弱拓扑下收敛，则相应收缩有共同 Lipschitz 界和原点界，每条局部一致收敛子列都将极限输入送到同一高斯。故收缩本身关于信号律连续，导数用差商取极限即可。
