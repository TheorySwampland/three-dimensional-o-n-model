# 给定折片漏线记录后，细线与全部远端的剩余依赖只经过有限室号

**原格研究推导，待复核。** 取[本棱的局部读法](localclass.md#局部分类)。$D$ 是包含一段闭棱 $L$ 的相对开片，$U_s$ 是该段在片内宽 $s$ 的管，令 $x$ 为 $U_s$ 的真角，$j$ 为 $D\setminus U_s$ 的真角。区分几何参数 $s$ 和格距 $1/n$。$\ell_n$ 是式 (1) 的局部标签，**在完整的 $D$ 上固定**，不随 $s$ 改写。以 $W$ 为距 $L$ 有固定正距的任意原格远表，允许整份三维外部及贴着 $D$ 外沿的面角。以下先固定这些几何，再取格距极限，最后送 $s$ 到零。

## 只需一枚离散标号

写 $P_n$ 为普通真空，$E=E_{P_n}$。则
$$
  \boxed{\quad
    \lim_{s\downarrow0}\limsup_n E\,
       \operatorname{TV}\big(P_n(dx,dW\mid j,\ell_n),\,
                 P_n(dx\mid j,\ell_n)P_n(dW\mid j,\ell_n)\big)=0 .
          \quad}                                                   \tag{1}
$$
所有远表可由最大的一份真角表按私有通道得到，故误差对这样的表一致。即使 $D$ 另行缩到该棱上的任意细宽度，每次重选 $\ell_n$，只须把 $s$ 留在该次宽度之后趋零。

用[给定多张面的有限磁报告 (3)](netrank.md#有限磁报告)，对任意 $\epsilon>0$，先取较小的内片 $D_0\subset D$ 严格包含 $L$ 并距 $W$ 正离，以 $D_0$ 为内端、$W$ 为外端，预读 $J_0=D\setminus D_0$。得到一份固定有限标号 $I$，使给定 $I,J_0$ 后 $D_0,W$ 的平均条件积误差上极限至多 $\epsilon$，各标号概率均为有界欧氏磁强代表。若把给定 $I,J_0$ 的两端换成独立边缘积，$D$ 边缘未改。因此再把 $D$ 上的任何函数 $j,\ell_n$ 加入预读，给定 $(I,j,\ell_n)$ 后两端条件积的总误差至多 $C\epsilon$。这是把一次总变差通过同一投影再取两份边缘积。

另一方面，每个 $P_n(I=i\mid D)$ 由[磁芽投影](netgerm.md#夹逼)有 $\mathcal D$ 上的强代表。由[完整片的生成 (2)](localclass.md#局部分类)，这些代表可用 $\ell$ 和固定正离 $L$ 的片内磁函数逼近。故
$$
       \lim_{s\downarrow0}\limsup_n
         E\,\operatorname{TV}\big(P_n(dI\mid D),
                                   P_n(dI\mid j,\ell_n)\big)=0 .
$$
这等价于给定 $j,\ell_n$ 后 $x$ 与 $I$ 的平均条件积误差趋零。先在给定 $j,\ell_n,I$ 后作条件独立替换，再把 $x$ 核换为只给 $j,\ell_n$ 的核，最后忘去 $I$。令 $\epsilon\downarrow0$ 即得 (1)。

## 消去远处控制的似然损失

令 $\widetilde P_n=P_n(dj,dW)P_n(dx\mid j)$，并记
$$
   k_n=\frac{P_n(dx\mid j,W)}{P_n(dx\mid j)},\qquad
   r_n=\frac{P_n(\ell_n=\ell_n(x,j)\mid j,W)}
               {P_n(\ell_n=\ell_n(x,j)\mid j)} .
$$
分数中先固定取值再取条件概率，零分母处可记零。于是
$$
      \lim_{s\downarrow0}\limsup_n \|k_n-r_n\|_{1,\widetilde P_n}=0,
      \qquad
      \boxed{\quad
          \limsup_{s\downarrow0}\limsup_n P_n(k_n>K)
                                \le\frac{|\Gamma|}{K} .
          \quad}                                                   \tag{2}
$$
第一式正是两倍 (1) 的误差。给定 $j$ 后，$P_n(\ell_n\mid j)$ 的实际原子小于 $\eta$ 的概率至多 $|\Gamma|\eta$。故 $P_n(r_n>K)\le|\Gamma|/K$。若 $k_n>K,r_n\le(1-a)K$，有 $|k_n-r_n|\ge a k_n$，支付第一式后送 $a\downarrow0$。这个上尾常数不依赖已选折片宽度及远端间隙，可在固定它们后把 $s$ 选得足够小。它只是在真实取样的上尾，没有宣称倒数在独立积中紧。
