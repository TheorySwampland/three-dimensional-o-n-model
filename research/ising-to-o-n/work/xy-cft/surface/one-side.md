# 单端磁投影已经决定真实荷的能量

**条件定理，研究推导待复核。** 三维最近邻临界自由 XY，取[全格距非零共形磁场](../normalization.md)，普通复磁腿 $Z$ 的二点为 $|x-y|^{-2h}$。沿用[真实单点的结论](descent.md)中的相邻单重底层 $Y,M$，内部荷 $k-1,k$，能量为 $p,m$，$Y Z\bar M$ 的系数严格正。这里 $k\ge2$ 固定。

沿某个格距列对真实格点谐波 $e^{\mathrm i(k-1)\theta_x}$、$e^{\mathrm i k\theta_x}$ 各取正单位，分别记为 $Y_a,O_a$。假定其与任意多普通磁腿的分离核在紧集有联合极限。所需的高荷至多两枚，另需四枚 $Y_a$ 的分离读数有界。作以下识别。

* 仅用 $Y$ 和普通磁点时，至多两枚 $Y$ 的配对均由磁径向理论给出。
* 对仅用**一枚** $O$，至多一枚 $Y$，再加任意普通磁点的核，$O$ 由磁径向理论中的一个非零本征向量 $v$ 给出，$Dv=dv$，内部荷为 $k$。

则
$$
              \boxed{\qquad d=m,\qquad v=c M,\quad c>0.\qquad}      \tag{1}
$$
没有假设含有两枚 $O$ 的读数也由这枚 $v$ 给出。特别 $Q(y)=\langle O(0)\bar O(y)\rangle$ 不预置为纯幂，也不预置没有磁场不可见的余项。本文只判定单端的磁投影。

## 三点非零

用[两访记号](descent.md#两访与四腿) $A,Q,F,G,K$。由 $v\ne0$，存在一张 $k$ 枚普通负腿的词 $\bar T$ 使 $\langle O(0)\bar T\rangle>0$。否则对任意净荷 $-k$ 普通词 $W$，先在原格上取 $O_a$ 的 $k$ 个实际负伙伴，按[真实配对的分组上界](../stress/ring.md#保留真实配对)得
$$
       \langle O(0)W\rangle
            \le \sum_{\bar T\subset W_-,\ |\bar T|=k}
                \langle O(0)\bar T\rangle\langle W\setminus\bar T\rangle=0 .
$$
这与反演磁词的稠密性矛盾。所有这些分离读数非负。

取 $y=2e_1$，记 $\vartheta$ 为中间坐标面反射。$\bar T_s$ 为 $\bar T$ 的全部位置乘 $s$，不另加权。若 $F$ 恒为零，则由[差向换号](descent.md#三点不能恒为零)，对任意中性普通词 $W$ 有
$$
               A\langle O(0)\bar O(y)W\rangle
                       =Q(y)\langle Y(0)\bar Y(y)W\rangle.
$$
这里只用换号后两个因子在固定分离位置的有界性，其中一项恰为三点 $F$。令 $W=\bar T_s\,\vartheta T_s$，反射 Cauchy 给
$$
   A\,s^{-2d-2kh}|\langle O(0)\bar T\rangle|^2
      \le Q(y)\langle Y(0)\bar Y(y)\bar T_s\,\vartheta T_s\rangle
      \le C Q(y)\,s^{-2p-2kh}.
$$
最后一步只用 $Y$ 是磁理论中的初级态。两端分别在固定小球内，把近点词乘上 $s^{p+kh}$ 后按[径向伸缩和两端配对](../stress/radial.md#两个任意径向态的分离配对)有界。因 $d\ge m\ge p+h$，这是矛盾。故 $F$ 不恒为零。

## 把远端的最低次读出来

对一片开集中的 $y$ 可取离轴小球 $U$ 使 $F$ 在其上严格正。[两访第二式 (4)](descent.md#两访与四腿)及[再缩至荷底 (9)](descent.md#用同一张背景降到荷底)只用一枚 $O$，不要求 $K_i v=0$。故得
$$
                   \langle O(0)\bar M(y)\rangle>0 .                 \tag{2}
$$
此时 (2) 仍允许 $v$ 含有 $M$ 的后裔。由平移和共轭可选固定非零 $y_0$ 使
$\langle M(0)\bar O(y_0)\rangle>0$。以下以此点为另一端。

## 同壳取一次二次型

以 $T$ 表 $k$ 枚正磁腿的无权点列，在单位球内的固定紧环带各取互离的小盒。$\pi$ 为这些小盒上的有界概率密度，$T_s$ 指按 $s$ 缩小的位置表。可选盒使
$$
       \langle O(0)\bar T\rangle\ge c_1>0,\qquad
                \langle M,[T]\rangle\ge c_1>0                      \tag{3}
$$
在盒上同时成立。前者已证不恒为零，后者由[纯荷词在最低层非零](simple.md#三因子与秩)。两者都在分离位置实解析、非负，故可取共同开片。用 $\pi$ 对下式取平均，两个点表独立。

在原格用[定向数内积 (1)](../pole/gram.md#有限图内积)，把其中两端换为 $P=k\cdot0,\ Q'=k\cdot y_0$，中介用 $T_s$ 的格点表。对端向量和中介向量的平均作一次 Cauchy，得
$$
 \begin{aligned}
  \left(\int
       \langle O(0)\bar T_s\rangle
       \langle T_s\bar O(y_0)\rangle\,d\pi(T)\right)^2
   &\le Q(y_0) \iint
       \langle T_s\bar S_s\rangle
       \langle O(0)O(y_0)\bar T_s\bar S_s\rangle
                                      \,d\pi(T)d\pi(S)\\
   &\le Q(y_0) \iint
       \langle T_s\bar S_s\rangle
       \sum_{\substack{U\sqcup V=T\sqcup S\\ |U|=k}}
           \langle O(0)\bar U_s\rangle
           \langle O(y_0)\bar V_s\rangle \,d\pi(T)d\pi(S).
 \end{aligned}                                                       \tag{4}
$$
两边每种格点单位出现次数相同。第二个不等式仍是在原格按原点的实际伙伴分组，只用各组全部配法之和。这使右端除了 $Q(y_0)$ 以外仅含单端配对和纯磁词。

给出积分次序。先固定 $s>0$ 充分小，在原格用格胞概率作 $\pi$。第二行的两个单端读数即使负腿重合，仍有可依赖 $s$ 的固定上界，由[真荷对任意普通腿的相对比较 (1)](../pole/signal.md#一般阶与单腿反射)及任一固定分离构形有界得到。第一因子用普通 Wick，短距离只可能在两份表对应的标签之间。每条 Wick 边使用不同变量，故对角附近的积分由普通二点无接触而趋零。在第一行积分同样可先以第二行作上盖。于是 (4) 确实成立。

由 (2)、(3) 和 $s^{D-m}$ 的最低层极限，(4) 左侧至少为
$$
             c_2 \big(s^{-d-kh}s^{m-kh}\big)^2 .
$$
右侧的每组分配在互异位置有
$$
       \langle O(0)\bar U_s\rangle\le C s^{-d-kh},\qquad
       \langle O(y_0)\bar V_s\rangle\le C s^{m-kh}.
$$
第一项用本征性和[同号同壳转移](simple.md#同壳转移)。第二项将全部正腿的词在一个固定小球中按荷 $k$ 传播至外侧，所需内端范数由同号同壳转移一致控制。两式均不要求同号腿的间距有下界。余下的普通 Wick 积分至多为 $C s^{-2kh}$，由 $2h<3$。故
$$
          s^{2(m-d)-4kh}\le C Q(y_0)\,s^{m-d-4kh} .
$$
送 $s\downarrow0$ 得 $d\le m$，而 $d\ge m$ 始终成立。单重性及 (2) 证明 (1)。
