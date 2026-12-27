# 两道真角记录给出真实边缘乘积的尾

**原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$ 的时间对称零面，取[变宽间隔的两道记录 (3)、(9)](pinch.md#距离随位置改变的两次测量)。在其几何中，即使两个量子端的联合态按任意方式取子态，也能保留测量成功概率的对数费用。这里取子态意指正泛函序支配。选择可以同时接触两个量子端。

## 结论

在零层预读任意真角 $Z$，记结果为 $z$。$E,F$ 是未测的两端，$E$ 在直径 $R$ 的框内。固定有限点集 $\mathcal P$，允许为空，置
$$
     a(x)=\min\{W,t+\operatorname{dist}(x,\mathcal P)\},\qquad
     1\ll t\le W\le R,\qquad
     m=(1+R/W)^2+1+\log(W/t).
$$
要求 $\operatorname{dist}(x,F)\ge c_0 a(x)$ 对每个 $x\in E$ 成立。空集距离取无穷。取足够大的自由盒，所需附近的固定倍框落在盒内。也可取无限自由态及有限记录。

记真实条件量子态为 $\rho_z$，边缘积为 $g_z=(\rho_z)_E\otimes(\rho_z)_F$。可在两端分别追加任意局部量子通道，输出仍用原记号，$g_z$ 取输出的边缘之积。则
$$
             \boxed{\quad
       E_z\operatorname{Tr}(\rho_z-e^v g_z)_+
                             \le C\exp(Cm-cv),\qquad v\ge0 .
                    \quad}                                         \tag{1}
$$
此处及下文 $E_z$ 一律对原律。两端通道可依赖 $z$。令 $0\le f_z\le\rho_z$，$p_z=\operatorname{Tr} f_z$，$p=E_z p_z$。则
$$
         \boxed{\quad
             E_z\,p_z I_{f_z/p_z}(E:F)
                    \le C p[m+\log(1/p)] .
                      \quad}                                       \tag{2}
$$
零概率的项取零。常数只依赖原格、$c_0$、框余量和 $\mathcal P$ 的点数上界。特别未要求 $f_z$ 由一端的局部收缩给出。

## 各端只用邻近它的一道记录

在删去 $Z$ 后置 $u(x)=\operatorname{dist}(x,E)$，取充分小的固定 $\eta>0$，使用
$$
  C_1=\{0<u/a\le\eta\},\quad U=\{u/a\le2\eta\},\quad
  C_2=\{2\eta<u/a\le3\eta\},\quad V=(U\cup C_2)^c .
$$
补集始终在未测部分取。$V$ 含 $F$，先在 $E,V$ 上证明 (1)。以 $x,y$ 为 $C_1,C_2$ 的真角记录，$\pi_z$ 为它们的联合条件律。写
$$
           r_{z,x}=\rho_{E\mid z,x},\qquad
           s_{z,y}=\rho_{V\mid z,y},\qquad
           T_{z,x,y}=\rho_{EV\mid z,x,y}.
$$
只测 $z,x$ 后内侧 $E$ 与整外侧仍为纯态。只测 $z,y$ 后内侧 $U$ 与整外侧 $V$ 亦然。因此[指数矩 (9)](pinch.md#让分片数与概率对数相加)和[Schmidt 尾 (5)–(6)](../guard/amplitude.md#正的秩一分解)给出
$$
   E\sum_{l>e^{v/2}}\lambda_l(r_{z,x})
        +E\sum_{l>e^{v/2}}\lambda_l(s_{z,y})
        +P\{i(C_1:C_2\mid Z)>v\}
           \le C e^{Cm-cv},                                        \tag{3}
$$
$\lambda_l$ 依次为降序本征值。每个谱只要求**一道**测量的界，第二项用 $U$ 的谱。

令 $P_{z,x},Q_{z,y}$ 分别为 $r_{z,x},s_{z,y}$ 在 $[e^{-v},1]$ 的谱投影，记 $L=P_{z,x}\otimes Q_{z,y}$。由 (3)，
$$
   E\operatorname{Tr}(1-L)T_{z,x,y}\le C e^{Cm-cv}.
$$
事实上固定 $z,x$，对 $y$ 的条件律平均 $T$ 的 $E$ 边缘，得到 $r_{z,x}$。前 $e^{v/2}$ 项中小于阈值的总和至多 $e^{-v/2}$，余下用 (3)。另一边同理。取
$$
  T'_z= \int_{\{i\le v\}} L T_{z,x,y}L\,d\pi_z(x,y),
             \qquad i=i(C_1:C_2\mid Z).
$$
因 $T\le1$，
$$
      LTL\le L\le e^{2v}r_{z,x}\otimes s_{z,y}.
$$
在所留积分中 $\pi_z$ 至多为 $e^v$ 倍它的两边缘积。故 $T'_z\le e^{3v}(\rho_z)_E\otimes(\rho_z)_V$。又
$$
   E_z\|\rho_{EV\mid z}-T'_z\|_1
       \le P\{i>v\}+2\sqrt{E\operatorname{Tr}(1-L)T}
       \le C e^{Cm-c'v}.
$$
这里使用 $\|T-LTL\|_1\le2\sqrt{\operatorname{Tr}(1-L)T}$，将两项差在 $T^{1/2}$ 处分开即可。以 $v/3$ 代替 $v$ 得 (1)。丢掉 $V$ 中多出的部分及两端各自作通道都保留此式，由正部迹的效果变分公式即得。

## 一份受支配态的两谱尾

设 $0\le f\le\rho$，$g$ 为上面的边缘积，先在有限输出上做。记 $P_\lambda,Q_\mu$ 为 $f,g$ 的正谱投影，令 $x=\log(\lambda/\mu)$，给质量 $\lambda\operatorname{Tr}(P_\lambda Q_\mu)$。这里 $\operatorname{supp}f\le\operatorname{supp}g$。用 $M_f$ 表该质量测度，则
$$
 \boxed{\quad
    M_f\{x>v\}
       \le 2e^{-v/2}\operatorname{Tr} f
                            +2\operatorname{Tr}(f-e^{v/2}g)_+ .
        \quad}                                                      \tag{4}
$$

确实令 $r=(f-e^{v/2}g)_+$，由 $f\le e^{v/2}g+r$，有
$$
              f^{1/2}=e^{v/4}g^{1/2}A+r^{1/2}B
$$
其中 $A,B$ 为收缩。可以先将 $(e^{v/4}g^{1/2}\xi,r^{1/2}\xi)$ 送到 $f^{1/2}\xi$，在此列值域的正交补取零，再取伴随。把上式放进
$$
                \sum_\lambda\|Q_{(0,\lambda e^{-v})}
                                        f^{1/2}P_\lambda\|_2^2 .
$$
第一项平方和至多 $e^{-v/2}\sum_\lambda\lambda\|AP_\lambda\|_2^2$，第二项至多 $\operatorname{Tr}r$，得 (4)。

将 (4) 用于各 $z$，第二项正部迹按序支配及 (1) 上盖。故
$$
     E_z\int x_+\,dM_{f_z}
           \le \int_0^\infty\min(p,Ce^{Cm-cv})\,dv
           \le Cp[m+\log(1/p)] .
$$
以 $g_z$ 为产品参考，
$$
     p_z I_{f_z/p_z}(E:F)
        \le p_z D(f_z/p_z\Vert g_z)
        \le \int x_+\,dM_{f_z}+p_z\log(1/p_z).
$$
对最后一项用 Jensen 即得 (2)。无限维时可对各端取递增的有限矩阵压缩和一个余下标号，对互信息用下半连续性与 Fatou 即可。若未取子态，(4) 还给原联合态对边缘积的正对数比有指数尾，负向用 $\int e^{-x}dM_{\rho_z}\le1$。

## 带实源的时间对称权

还可令 $P$ 为原来的经典律，$Q$ 为新律。要求

* 对 (3) 中涉及的各份经典联合记录，$L=dQ/dP$ 存在，$E_P L^2\le K$。对整图有此界就足够。
* 加源后仍有同一上半壳的[正秩一分解 (1)](../guard/amplitude.md#正的秩一分解)，零面振幅为零面概率的正平方根。时间反射对称的实单点源满足这一条，在零面每个源项一半计入上半振幅。上半盒只有一侧加源来制备实向量时，用同一半盒的反射双份计算其概率。

则 (1)–(3) 对新律仍成立，只将 $m$ 换成 $m+\log K$。确实对相应记录 $U,V,J$，令 $L_S$ 为限制到 $S$ 的经典似然比，则
$$
    i_Q(U:V\mid J)
      =i_P(U:V\mid J)+\log L_{UVJ}+\log L_J
                            -\log L_{UJ}-\log L_{VJ}.
$$
每一 $L_S$ 都有 $E_Q L_S\le K,\ E_Q L_S^{-1}\le1$，旧密度 $i_P$ 在新律下用 Cauchy 及原正指数矩 (9)。于是各新密度仍有 $E_Q\exp(c|i_Q|)\le C\exp(Cm+C\log K)$。重新按 (3) 证明即可。此论证不要求新旧态的量子密度矩阵满足算子序支配。
