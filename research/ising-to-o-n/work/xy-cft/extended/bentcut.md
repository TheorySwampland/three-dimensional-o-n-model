# 非零不可辨号迫使任意局部比值下的弯切口有严格正的远荷配对

**原格研究推导，待复核。** 取[单棱局部化](localclass.md)的长方体闭壁 $S$ 及棱内部一只固定闭段 $L$，真空为 $P_n$。假设 $N_S(L)\ne0$。固定远离 $L$ 的一只平孔 $X$ 及其平面环 $J_X$，局部号为 $\ell_X$。取棱段的任意足够窄的合格折片 $D$，含 $L$ 的固定正宽相对邻域。按[细线余核](linekernel.md)取更细的 $U_s\subset D$，$s\downarrow0$。置
$$
             J_U=D\setminus U_s,\quad
               Z=S\setminus(X\cup U_s),\qquad l=(x,u),
$$
其中 $x,u,z$ 为相应真角，$z$ 含 $j_X,j_U$。取局部真核
$$
          m_X=P_n(dx\mid j_X),\qquad
          m_U=P_n(du\mid j_U),\qquad m_z=m_X m_U.
$$
角密度均对相应的乘积 Haar 概率读取。

## 两个核

在 $X$ 上取非负的局部切口
$$
       T_X(x,x';j_X)
        =\sqrt{m_X(x)m_X(x')}\,
             \mathbf1_{\{\ell_{X,n}(x,j_X)\ne\ell_{X,n}(x',j_X)\}} .
$$
因为受非负秩一投影核逐值上盖，$T_X$ 的算子范数至多一。在 $U_s$ 任取正函数 $g_n(u,j_U)$，可依赖 $s,D$。先设逐格有界且下界严格正，不要求一致。取
$$
       T_U(u,u';j_U)
         =\sqrt{m_U(u)m_U(u')}\,\frac{g_n(u,j_U)}{g_n(u',j_U)} .
$$
在两处把原角分为内、外两份，与内、外相连的邻键各用相应的角。留在壁内的键若遇切口各给内外一半。用 $T_X,T_U$ 连接对应的两份角，给全格仍按未切的真空配分归一。以 $Z_X,Z_U$ 分别表相应实际非负插入量。具体可把内侧值保留为原角，对外侧副本用 Haar 积分，除去被改的原键权。另一方向只相当于换副本记号。

有 $c>0$ 只依赖固定的 $X,L,S$ 和原磁聚点，使
$$
 \boxed{\quad
      \lim_n E Z_X=0,\qquad
      \liminf_{s\downarrow0}\liminf_n E[Z_X Z_U]\ \ge c .
       \quad}                                                      \tag{1}
$$
第二个常数**不依赖 $D$ 的宽度，也不依赖比值 $g_n$**。一旦固定 $D$，$s$ 的位置可取得任意小。此结论是原格正配对的下界，没有把弯切口看成平面上的量子收缩。

第一式用整张过 $X$ 的平面作时间零面。按[一个平孔的两端标签](deltalabel.md#在两孔图局部化)，真空中只读该孔外的原角即可判别 $\ell_{X,n}$ 到零概率误差。若给孔外全平面抽 $x$ 的核为 $p$，$T_X$ 的真空矩阵元是
$$
           \int \sqrt{p(dx)m_X(dx)}\sqrt{p(dx')m_X(dx')}
                               \,\mathbf1_{\{\ell_X\ne\ell'_X\}}
$$
再对余面平均，故 Cauchy 后趋零。这里 $\int p\,m_X$ 不作为重合概率使用。同时 $Z_X$ 在包住控制圈的任意固定正余量壁上的 $m$ 有共同上界，见[正核切口](../clock/shell.md#切口的两份配分)。

## 用两份真角检验

令 $p_z(dl)=P_n(dl\mid z)$。给 $z$ 后独立抽 $l,l'$，记所得联合概率为 $\nu_n$。有固定 $\epsilon>0$ 使
$$
          \liminf_{s\downarrow0}\liminf_n
               \nu_n\{\ell_X\ne\ell'_X\}\ge\epsilon .              \tag{2}
$$
事实上 $\ell_X$ 在真空中正是[删去远平孔的标签](segmentlaw.md#固定缺口外的一个离散变量) $b$。给 $Z$ 的预测在 $s\downarrow0$ 后趋于给 $\mathcal B_L$ 的预测，按该处的夹逼即可。独立两抽的错误概率趋于
$$
          E_\pi\!\left[1-\sum_{\alpha\in\Gamma}
                        \Pr_\pi(b=\alpha\mid\mathcal B_L)^2\right]>0 .
$$
严格正由 $N_S(L)\ne0$。此式不含 $D$。

置 $w_z(l)=\sqrt{m_z(l)/p_z(l)}$。在 $\nu_n$ 下，$w_z(l),w_z(l')$ 的倒数紧，常数在上述迭代意义下不依赖 $D$。确实
$$
         w_z(l)^{-2}
           =\frac{P_n(x\mid z,u)}{P_n(x\mid j_X)}
                          \frac{P_n(u\mid z)}{P_n(u\mid j_U)} .
$$
第一因子的真空上尾由[预读面的条件信息](../guard/square.md#先测任意面片后的经典费用)控制。分子只给 $S\setminus X$，与 $s,D$ 都无关。第二因子在真律上的上尾由[细线的有限号控制 (2)](linekernel.md#消去远处控制的似然损失)给出。故
$$
      \liminf_{s\downarrow0}\liminf_n
           E_{\nu_n}\big[w_z(l)w_z(l')\mathbf1_{\{\ell_X\ne\ell'_X\}}\big]
                                     \ge c>0 .                      \tag{3}
$$

## 真实的内外配分

在 $S$ 上将真空边缘写成
$$
                 P_{n,S}(dl,dz)=A(l,z)B(l,z)\,dl\,dz ,
$$
$A,B$ 分别为给定壁角的内、外部配分，壁内键各半，常数乘回原归一。可先在有限自由图上取，再按外部真实边缘与已知内配分定义 $B$。切口期望按原格逐项积分恰为
$$
      \int dz\,dl\,dl'\, A(l,z)B(l',z)
                         T_X(x,x';j_X)T_U(u,u';j_U).
$$
每个固定 $z$ 下把 $l,l'$ 对换作算术平均，取几何平均下盖。$T_X$ 对称，$T_U$ 的两个比值准确消去。即得
$$
          E[Z_X Z_U]\ge
             E_{\nu_n}\big[w_z(l)w_z(l')\mathbf1_{\{\ell_X\ne\ell'_X\}}\big].
$$
结合 (3) 证得 (1)。若允许 $g_n$ 用全部远角控制，则可在 $U_s$ 一侧补上两份配分不等的比值，但会失去局部性。

最后，(1) 的两切口下界对任一非负角乘子也有版本。若额外乘子给出一份只读 $z$ 的事件，(2) 中只须保证交该事件后仍有固定正质量。若交的事件分别读 $l,l'$，要求同时成立，则只要对换两表后事件不变，同一结论仍成立。这些版本可用于先限到本地角的合格集合。
