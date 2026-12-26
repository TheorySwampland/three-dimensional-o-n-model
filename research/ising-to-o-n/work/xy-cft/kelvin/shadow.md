# 同一条双副本开迹与两种镜面折叠

**有限图推导，待复核。** 零场铁磁 XY 图，有镜面 $S$ 和两侧 $L,\vartheta L$。假设两开半图间没有边，边强关于镜面对称，镜面内边在两侧各分一半强度。记 $x'=\vartheta x$，取 $x,y\in L$。令 $\mathcal A$ 为从 $x$ 至 $y$ 一直在开半图 $L$ 内的事件。考虑三份测度。

* $M_{xy}$ 是[两份独立物理流](../separated/prefix.md)的开迹，质量 $G_{xy}$。物理源为 $x-y,0$，$\alpha$ 取两份的差，$\eta$ 取和。
* $N^-_{xy}$ 是[单份镜面折叠](../separated/reflection.md)中从 $x$ 直连至 $y$ 不触面的质量，$\alpha$ 取原图两半的差，$\eta$ 取和。已知总量 $D_{xy}=G_{xy}-G_{xy'}$。
* $N^+_{xy}$ 从同一单份有源图出发，$\alpha$ 取两半的和，$\eta$ 取差。仍只在 $L$ 内配对 $\alpha$，也只保留 $x$ 至 $y$ 的直接连接。这时总量至多 $G_{xy}$。

三种读法均保留步列、所读 $\eta$ 方向以及每次配对的绝对份额。第一种把第二份物理流先反向，等价于用和方向配对的习惯。

## 共同上界

有测度不等式
$$
          \boxed{\quad \mathbf1_{\mathcal A} M_{xy}\le N^+_{xy},
                          \qquad N^-_{xy}\le N^+_{xy} .\quad}       \tag{1}
$$
故
$$
  \int |dN^+_{xy}-dN^-_{xy}|\le G_{xy'},\qquad
  \int(\mathbf1_{\mathcal A}dM_{xy}-dN^-_{xy})_+\le G_{xy'} .
$$
在 $M$ 的全空间路记录上，把两个 $N$ 补零。则
$$
 \int|dM_{xy}-dN^-_{xy}|
       \le 2 M_{xy}(\mathcal A^c)+G_{xy'}.
$$
更准确地，$\int(dN^-_{xy}-dM_{xy})_+\le M_{xy}(\mathcal A^c)$。这用的是 $N^+$ 的总量上界以及 (1)。它没有将 $M$ 触面的概率压到镜像二点之下。

采用[边界荷](port.md)的记法。令 $\mathcal Z$ 为全图真空配分，$Z_p$ 为左半的配分系数，边强乘 $p_i p_j$。镜面振幅永远为一。对 $\mathcal C_0=\{r\in\mathbb Z^S:\sum r_i=0\}$ 置
$$
       b(r)=\mathcal Z^{-1/2}Z_1(-r).
$$
由镜面对合，$\|b\|_2=1$。对一份未触面的完整路记录 $\lambda$，记 $p_i^2=1-T_i$ 为留给余图的份额，$Q$ 为所读 $\eta$ 散度，
$$
       P=(x-y-Q)/2,\qquad
       c_\lambda(r)=\mathcal Z^{-1/2} Z_p(P-r).
$$
这是中性的整数背景。用 $d\omega(\lambda)$ 收入所选边的 $J_e/2$、辅助方向选择和配对时间的 Lebesgue 测度，见[末态平方](../separated/terminal.md)。令 $(Jc)(r)=c(-r)$，则
$$
 \begin{aligned}
      dN^+_{xy}(\lambda)&=\|c_\lambda\|_2^2\,d\omega(\lambda),\\
      dN^-_{xy}(\lambda)&=\langle c_\lambda,Jc_\lambda\rangle\,d\omega(\lambda),\\
      \mathbf1_{\mathcal A}\,dM_{xy}(\lambda)
                     &=|\langle b,c_\lambda\rangle|^2\,d\omega(\lambda).
 \end{aligned}                                                       \tag{2}
$$
确实，单份折叠中 $\alpha$ 为两半之差时，整段 $\alpha$ 散度 $x-y$，$\eta$ 散度 $Q$，所以所读两半物理散度为 $(Q+x-y)/2,(Q-x+y)/2$。从 $x-y,0$ 分别减去，都是 $P$。镜面荷必须相反，故余图给出
$$
                  \mathcal Z^{-1}\sum_r Z_p(P-r)Z_p(P+r).
$$
若 $\alpha$ 为两半之和，所读第二半物理散度反号，剩余两荷为 $P,-P$。再用 $Z_p(A)=Z_p(-A)$，得到范数平方。最后两份独立流中每一份都要与另一侧未读的真空向量 $b$ 拼接，整图余荷是 $P,P$，因此有第三式。所有拼接均在开迹不触面时进行，配对用去的振幅只需在 $L$ 内扣除，未配对的边界无额外因子。

## 两类方差

用 $P_\pm=(I\pm J)/2$ 在边界荷空间投影，$b=P_+ b$。由 (2) 得
$$
 \begin{aligned}
     dN^+_{xy}-dN^-_{xy}
               &=2\|P_-c_\lambda\|^2\,d\omega,\\
     dN^+_{xy}-\mathbf1_{\mathcal A}dM_{xy}
               &=\|(I-b b^*)c_\lambda\|^2\,d\omega,\\
     dN^-_{xy}-\mathbf1_{\mathcal A}dM_{xy}
               &=\big(\|(P_+-b b^*)c_\lambda\|^2-\|P_-c_\lambda\|^2\big)d\omega .
 \end{aligned}                                                       \tag{3}
$$
前两式证明 (1)。最后一式中奇方差带负号，不能由前两式直接推断 $N^-$ 与避面测度的顺序。一个特别情形是 $S$ 只有一枚点，这时 $\mathcal C_0$ 也只有一个元素，三份未触面的测度相同。

若 $x,y$ 与镜面有宏观间隙，两个有量纲相同的非负数
$$
      \int\|(P_+-b b^*)c_\lambda\|^2d\omega,\qquad
      \int\|P_-c_\lambda\|^2d\omega
$$
之差恰好是 $M_{xy}(\mathcal A^c)-G_{xy'}$。后一项奇方差至多 $\tfrac12G_{xy'}$，即使保留任意 $[0,1]$ 路筛选也一样。偶方差尚无相应上界。
