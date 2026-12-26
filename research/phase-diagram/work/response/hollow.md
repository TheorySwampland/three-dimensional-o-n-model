# 用一层立方边界预测正场中的单点

研究推导，待复核。三维最近邻铁磁球面，固定 $N\ge2$，逆温度在正紧区间。取齐次场 $hX$ 的真实体极限，$0<h\le1$，记
$$
       u=P_\beta(h),\qquad M=M_\beta(h),\qquad S=M/h.
$$
取含点 $x$ 的有限集 $\Lambda\subset x+Q_l$，$l\ge1$，$|\Lambda|\le C l^3$。$\mathcal F$ 由其外部全部自旋生成。只用与 $\Lambda$ 相邻的外自旋作两次 DLR 平均，记
$$
    B_x=\mu_{\Lambda,0}^{s_{\Lambda^c}}(s_x),\qquad
           \delta_x=\mu_{\Lambda,h}^{s_{\Lambda^c}}(s_x)-B_x .
$$
第一份预测只算有限零场盒。下文期望及范数按真实 $h$ 场边缘计算，对任意固定外自旋没有声称同样的界。

## 预测偏差

若 $u l^4\le C_0$，则
$$
  \boxed{\begin{aligned}
      \mathbb E_h|\delta_x|&\le C\big[h\min(S,l^2)+u l^3\big],\\
      \|\delta_x\|_p&\le C_p\sqrt{u l^3}\qquad(1\le p<\infty),\\
      \mathbb E_h|\delta_x|^2&\le C_\epsilon u\, l^{5/2+\epsilon}
                                        \qquad (\epsilon>0).
  \end{aligned}}                                                    \tag{1}
$$
常数可读 $C_0$。第一行用的是向量模长的一次矩，允许不同位置的预测偏差没有共同方向。

写 $Z=h\sum_{y\in\Lambda}X_y$，$v=u l^3$。有场态中用[逐点棋盘](../sampling/sparse.md#在指定位置加场)铺满 $e^{\lambda Z}$，场强变为 $(1+\lambda)h$。对任意实数 $\lambda$ 得
$$
   \log\mathbb E_h e^{\lambda Z}
         \le |\Lambda|[P_\beta(|1+\lambda|h)-u]
         \le C v(1+\lambda^2).
$$
先在偶周期取单点棋盘，再送体积。末步用实场增压非负及 $P(s)/s^2$ 不增。特别用 $\lambda=\pm1/\sqrt v$，有 $\|Z\|_p\le C_p\sqrt v$，且 $\|e^{|Z|}\|_p\le C_p$，因为 $v$ 有界。

由于 $\mathbb E_h[(s_x-B_x)e^{-Z}\mid\mathcal F]=0$，恰有
$$
          \delta_x=\mathbb E_h[(s_x-B_x)(1-e^{-Z})\mid\mathcal F].
$$
用 $|1-e^{-Z}|\le |Z|e^{|Z|}$ 得 (1) 第二行。再换成线性项，
$$
   \delta_x=\operatorname{Cov}_h(s_x,Z\mid\mathcal F)
               +\delta_x\mathbb E_h[Z\mid\mathcal F]+\xi,
                     \qquad \mathbb E_h|\xi|\le C v .
$$
第二项也已由刚证的二阶界及 Cauchy 控制到 $C v$。没有在外界稀有时除以小的条件配分。

对于条件协方差用[实向量标记路 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，得
$$
  \mathbb E_h|\operatorname{Cov}_h(s_x,Z\mid\mathcal F)|
    \le h\sum_{y\in\Lambda}\mathbb E_h K^\circ_{xy}
    \le h\sum_{y\in\Lambda}\langle Y_xY_y\rangle_h
    \le C h\min\{S,l^2\}.
$$
$Y$ 为横轴。第二步用[恢复未接触记录的部分](../sign/bridge.md#避开中间点的部分)，直接在有限周期给出所有外点，逐路保留 $\Lambda$ 内的路径，按真实外边缘平均。被削弱的点全在盒内，约去条件分母后恢复原图，原图横轴空着，故这些路的总和至多为真实横核。局部函数只涉及一层外界，送极限即可。末步由 Ward 行和及[单点最大相关](../../../ising-to-o-n/work/continuity/maximal.md#反射正性的任意块最大相关界)的 $C/(1+|x-y|_\infty)$ 上界。于是得 (1) 首行。

再由 $u\le h^2 S\le 2u$，
$$
          \frac{\mathbb E_h|\delta_x|}{\sqrt v}
            \lesssim \frac{\min(S,l^2)}{\sqrt{S l^3}}+\sqrt v
            \lesssim l^{-1/2}.
$$
将 $\delta_x/\sqrt v$ 的一次范数与任意高固定阶范数插值到二次，平方所得下降幂为 $(p-2)/(2p-2)$，得 (1) 末行。

## 两只相互分离的盒

若两点 $x,y$ 相距至少 $r$，两份预测盒各限在本点的 $Q_l$ 内，$r\ge 8(l+2)$，写 $E_x=s_x-B_x$。有
$$
 \boxed{\quad
     |\mathbb E_h(E_x\cdot E_y)|
          \le C_\epsilon u\left[
            \min\{S,l^4/S\}+u l^6+\frac{l^{7/2+\epsilon}}r\right] .
      \quad}                                                       \tag{2}
$$
零场期望恰为零。实际上条件于两个盒以外的自旋后，内部分布独立，因此左边只须读 $\delta_x,\delta_y$。均值乘积用 (1) 首行。余下对两个半径至多 $l+1$ 的边界函数用[块最大相关 (1)](../../../ising-to-o-n/work/continuity/maximal.md#结论)和 (1) 末行。这里用的是有场态的无条件最大相关，正场的空间对称、反射正性与混合性见[邻温轴值](../fieldpower/single.md#压强半径内的真横向读数)。

有界的 $r$ 可直接选两份单点盒，只要两个中心不相邻。条件独立仍成立，(1) 第二行给 $O(u)$。这也处理最短的镜距二。
