# 中间一小段的投影交换子决定整条质量乘子

**条件定理，研究推导待复核。** 在三维临界磁共形列 M，$1/2<\Delta<1$，取[纯磁压缩流](../insertion/projection.md)或[单周期的磁板实现](../insertion/single-field.md)。下文的局部荷均为原压缩流，未作伸缩平均。若只在一段有正长度的圆柱时间上有[投影后的内外荷公式](weight.md)，一般不能直接把两个磁窗任意移动。这里证明在判定质量乘子时，小段信息已经足够。

## 结论

在[二次 Casimir 计数条件 (5)](compact.md#用二次-casimir-直接计数)下，
$$
      \boxed{\qquad B_J>0,\qquad
           P_0 k^\mu(f)\Omega=\mathcal J^\mu_{\rm M}(f)\Omega,
          \qquad d\rho(M)\ge\frac{dM}{16\pi B_J}.\qquad}           \tag{1}
$$
这里 $P_0$ 投影到反对称两磁腿空间的零 Casimir 部分，即规范磁模板及其全部平移生成的闭空间。$f$ 为任意时空测试，$\rho$ 是原格流的平移质量测度。本页不给 $P_2-P_0$ 上的原流，也未把原流多点自动换成规范模板。

更一般地，设已有 $B_J>0$，对 $Q=k^0(\alpha\otimes\chi)$ 及[磁对](compact.md#一份局部旋转的检验) $a(f,g)$，只取下列两组投影数据。

1. 对一组内外窗、实际局部荷及非零的 $G(f,g)$，有
$$
                  2\Im\langle P_0 Q\Omega,a(f,g)\rangle=G(f,g).
                                                                    \tag{2}
$$
2. 取任一固定的 $0<s_0<1$ 和空间单位向量 $e$。对每个 $L>0$，$f,g$ 支在
$$
                  (0,(1-s_0)L e),\qquad (0,-(1+s_0)L e)
$$
的充分小邻域。若 $\alpha,\chi$ 各支在时间、空间原点的充分小邻域，要求
$$
                 2\Im\langle P_0Q\Omega,a(f,g)\rangle=0 .           \tag{3}
$$
各窗可任意取实光滑紧支。只需对每个 $L$ 有一列 $\alpha$ 为积分一、一阶范数一致有界的时间近似恒等核。

这两条也给 (1)。第二条只检验共线两点附近，允许 $s_0$ 任意接近零；恰好中点 $s_0=0$ 会丢掉一个系数，在证明中避开。

## 由圆柱空区取得两组数据

先取[圆柱传播](compact.md)的 $h<\pi/2$，使计数条件的左端严格小于 $2h/(\sqrt2\pi)$。在正轨迹周围固定一枚内区，在负轨迹有外区，以正轨迹所在的[大双锥](compact.md#一份局部旋转的检验)作真正的空间截断荷。具体取空间球心 $(R,0)$，$R>\sec h$，空间截止在半径 $R-\delta$ 内为一，半径 $R-\delta/2$ 外为零，时间支撑在 $(-\delta/4,\delta/4)$、积分一，$0<2\delta<\sec h-\tan h$。对足够小的两窗，局部旋转和恒等关系均成立。故[投影式 (6)](compact.md#用二次-casimir-直接计数)给 $B_J>0$ 及 (2)。

改用支在时空原点小邻域的流，因与两段轨迹均类空，在这两个区域的作用都平凡。此时[对称多项式矩 (3)](compact.md#圆柱时间的内外区余量)右侧为零，故同一传播、计数证明给投影后的零式。可在 $(0,\pm1,0)$ 附近的固定小区域使用。选定 $s_0>0$ 充分小，将两窗中心分别移到 $(0,1-s_0,0),(0,-1-s_0,0)$，仍在该区域内。对任意 $L$，把整个磁换图先复合 $1/L$ 伸缩，在原来物理坐标下用宽度也乘 $L$ 的小邻域。因 Casimir 与磁伸缩交织，得到同一 $P_0$ 的 (3)。此处只用压缩流对所有局部测试的类空交换，未用它在磁伸缩下的一次变换律。

## 双焦点的动量坐标

按[零空间的平移谱 (4)–(7)](weight.md#零空间上只有一条标量乘子)，有实质量乘子 $m$，
$$
          P_0 k^\mu(f)\Omega=m(M)\mathcal J^\mu_{\rm M}(f)\Omega,
            \qquad \int_0^\infty \frac{|m(M)|^2}{1+M^2}\,dM<\infty .
$$
时间零的交换子，除去非零的两腿因子 $|x-y|^{1-2\Delta}$，在流中心取零时有双空间 Fourier 变换
$$
     \widehat U_m(p,q)=
           2\pi\big(|q|^{-1}-|p|^{-1}\big)
             m\!\left(\sqrt{(|p|+|q|)^2-|p+q|^2}\right).            \tag{4}
$$
每一空间逆变换用 $(2\pi)^{-2}$。故 (3) 给 $U_m$ 在所写每一对点附近为零。确实先将两磁腿的互离空间窗移到时间零，再让 $\alpha$ 趋于零点单位质量，最后将 $\chi$ 也取近似恒等核。由[时间零的双动量式](weight.md#时间零的双动量式)及其[绝对积分估计](weight.md#排除法向导数及对角项)，各步均在测试后成立。所得双腿分布在两个互离开集的乘积中为零，用实张量积测试即可。

以下给出 (4) 的一个显式支撑公式。置
$$
        u=(x-y)/2,\quad v=(x+y)/2,\quad b=|u|,\qquad
        m^\vee(r)=\frac1{2\pi}\int_{\mathbb R}
                                e^{\mathrm iMr}m(|M|)\,dM
$$
最后一式按温和分布理解。取 $u\ne0$，用 $v=-s u+\xi u^\perp/b$，$u^\perp$ 为 $u$ 的直角旋转。则在 $0<|s|<1$ 上，以 $(u,s,\xi)$ 表示分布的拉回，恰有
$$
     \boxed{\quad
       U_m(v+u,v-u)
             =\frac{s}{b\sqrt{1-s^2}}\,
                   m^\vee\!\left(b\sqrt{1-s^2}\right)\delta(\xi).
            \quad}                                                  \tag{5}
$$
在 $|s|>1$ 或 $\xi\ne0$ 处为零。$\xi=0$ 且 $|s|<1$ 意味着流在两个磁点的线段上，此时 $b\sqrt{1-s^2}=\sqrt{|x|\,|y|}$。

先对光滑紧支的偶延拓 $m$ 计算。记 $K=p+q$，$k=|K|$，$N=K/k$。忽略零测集 $k=0$，以 $M>0,0\le\theta<2\pi$ 参数化 $p$，
$$
      R=\sqrt{k^2+M^2},\qquad
      p=\tfrac12(k+R\cos\theta)N+\tfrac12 M\sin\theta\,N^\perp .
$$
故 $|p|=(R+k\cos\theta)/2, |q|=(R-k\cos\theta)/2$。$M=0$ 对应的线段是零测集，两焦距之和在其外为 $R>k$，所以变量代换一次覆盖。Jacobian 为 $(R^2-k^2\cos^2\theta)/(4R)$，乘上 (4) 中的倒长度差即为 $k\cos\theta/R$。相位为
$$
          K\cdot v+R(N\cdot u)\cos\theta+M(N^\perp\cdot u)\sin\theta.
$$
对角积分用单位圆盘的散度公式
$$
   \int_0^{2\pi}\cos\theta\,e^{\mathrm i(A\cos\theta+B\sin\theta)}
                   d\theta
       =\mathrm i A\int_{s^2+t^2\le1} e^{\mathrm i(As+Bt)}\,ds\,dt .
$$
因 $A^2+B^2=(K\cdot u)^2+M^2 b^2$，右边的圆盘积分中可将 $(A,B)$ 换为 $(K\cdot u,M b)$，前因子乘 $k/R$ 则成为 $\mathrm i K\cdot u$。在 $K$ 作逆变换，用 $m$ 的偶性得到
$$
    U_m(v+u,v-u)=\frac12
              \int_{s^2+t^2\le1}
                     \partial_s\delta^{(2)}(v+s u)\,m^\vee(bt)
                            \,ds\,dt .                              \tag{6}
$$
可先对 $v$ 取 Schwartz 测试完成 $K$ 积分，故无须非绝对换序。对 $s$ 积分变成两端的 Dirac 之差，
$$
       \frac12\int_{-1}^1
         \left[\delta^{(2)}(v+\sqrt{1-t^2}u)
                 -\delta^{(2)}(v-\sqrt{1-t^2}u)\right]
                                               m^\vee(bt)\,dt.
$$
由偶性把 $t$ 限于 $[0,1]$，在两项分别以 $s=\pm\sqrt{1-t^2}$ 换元，Dirac 给 $1/b$，即得 (5)。

对一般 $m$，取实偶光滑紧支近似，按 $(1+M^2)^{-1}dM$ 的平方范数收敛。由[二进绝对积分界 (9)–(10)](weight.md#排除法向导数及对角项)，(4) 在温和分布意义收敛，$m^\vee$ 也如此。在 (5) 的开区中 $b\mapsto b\sqrt{1-s^2}$ 是局部可逆的正伸缩，故对测试换元即得分布极限。没有在端点代入一般分布的点值。

## 乘子只能是常数

(3) 及 (5) 令 $m^\vee$ 在每个 $L\sqrt{1-s_0^2}$ 附近为零。确实在 $b=L,s=s_0,\xi=0$ 的邻域，非零系数可除去，$r=b\sqrt{1-s^2}$ 可代替 $b$ 作一个坐标，再在其余坐标测试即可。故 $m^\vee$ 由偶性支在原点。点支撑分布只有有限阶 Dirac 导数，所以 $m$ 是多项式。上述加权平方可积性只允许常数。因单位乘子在内外荷上给 $G(f,g)$，见[规范三点的时间零读数](weight.md#时间零的双动量式)或[规范 Ward](template.md)，(2) 固定该常数为一。代回平移谱正性即得 (1)。
